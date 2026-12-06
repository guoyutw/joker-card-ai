"""Independent full-engine candidate. No network, no model API, no mini migration."""
import argparse
import dataclasses
import hashlib
import itertools
import json
import math
import pathlib
import platform
import re
import sys
import tempfile
import time
import zipfile

ENGINE = "jackdaw 1.3.0"
UPSTREAM = "8a26e59a9675eb4bb63a3ae94ca9cf43f1e6e975"
ARTIFACT = 15905506202
ZIP_SHA = "cbcdd6a0d4d20f6368a20893a97890d1dfd99d9cd7c43507cdc8a1b57975ebf0"
WHEEL = "jackdaw-1.3.0-cp312-abi3-manylinux_2_28_x86_64.whl"
WHEEL_SHA = "bf0acb666bb023d18556bea0aea4eefb655f0857ab9f7ee9ae39cda241de11f5"
SCHEMA = 1
DEFAULT = {
    "reserve": 10, "rerolls": 1, "replace_margin": 8,
    "buy_threshold": 10, "prefer_four": 0, "discard_ratio": 1.0,
    "planets": ["c_jupiter", "c_saturn", "c_earth", "c_uranus"],
    "weights": {"j_joker":15,"j_jolly":12,"j_zany":12,"j_mad":12,
        "j_crazy":12,"j_droll":12,"j_banner":17,"j_mystic_summit":17,
        "j_misprint":16,"j_gros_michel":22,"j_cavendish":30,
        "j_supernova":25,"j_green_joker":24,"j_ride_the_bus":20,
        "j_half":17,"j_popcorn":20,"j_blue_joker":19,"j_raised_fist":16,
        "j_odd_todd":16,"j_even_steven":16,"j_abstract":20,
        "j_fibonacci":19,"j_steel_joker":15,"j_stencil":22,
        "j_hologram":24,"j_card_sharp":23,"j_blackboard":22,
        "j_hanging_chad":22,"j_photograph":23,"j_square":12}
}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def serial(x):
    return json.dumps(x, ensure_ascii=False, allow_nan=False, sort_keys=True)

def read(path):
    return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))

def write(path, obj):
    path = pathlib.Path(path)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
        f.write(serial(obj) + "\n")
        temp = pathlib.Path(f.name)
    temp.replace(path)

def install_local(path, directory):
    if sys.version_info < (3,12) or platform.system() != "Linux" or platform.machine() != "x86_64":
        raise RuntimeError("Candidate supports CPython 3.12+ Linux x86_64 only")
    p = pathlib.Path(path)
    data = p.read_bytes()
    if p.suffix == ".zip":
        if digest(data) != ZIP_SHA:
            raise ValueError("outer artifact SHA mismatch")
        with zipfile.ZipFile(p) as z:
            if z.namelist() != [WHEEL]:
                raise ValueError("unexpected artifact contents")
            data = z.read(WHEEL)
    if digest(data) != WHEEL_SHA:
        raise ValueError("wheel SHA mismatch")
    wheel = directory / WHEEL
    wheel.write_bytes(data)
    root = directory / "lib"
    root.mkdir()
    with zipfile.ZipFile(wheel) as z:
        for member in z.infolist():
            target = root / member.filename
            if not target.resolve().is_relative_to(root.resolve()) or (member.external_attr >> 16) & 0o170000 == 0o120000:
                raise ValueError("unsafe wheel member")
        z.extractall(root)
    sys.path.insert(0, str(root))
    import jackdaw
    if not pathlib.Path(jackdaw.__file__).resolve().is_relative_to(root.resolve()):
        raise RuntimeError("wrong jackdaw module loaded")
    from jackdaw.core.game import Game, IllegalActionError
    from jackdaw.engine import actions
    return Game, IllegalActionError, actions

def policy_merge(base, patch):
    if not isinstance(patch, dict) or set(patch) - set(DEFAULT):
        raise ValueError("unknown policy field")
    p = json.loads(serial(base))
    for k,v in patch.items():
        if k == "weights":
            if not isinstance(v,dict): raise ValueError("weights must be object")
            p[k].update(v)
        else: p[k] = v
    for k,limit in {"reserve":100,"rerolls":5,"replace_margin":100,
                    "buy_threshold":100,"prefer_four":100}.items():
        if type(p[k]) is not int or not 0 <= p[k] <= limit:
            raise ValueError("invalid "+k)
    if type(p["discard_ratio"]) not in (float,int) or not 0 <= p["discard_ratio"] <= 3:
        raise ValueError("invalid discard_ratio")
    if not isinstance(p["planets"],list) or any(not isinstance(v,str) or not re.fullmatch(r"c_[a-z_]+",v) for v in p["planets"]):
        raise ValueError("invalid planets")
    if any(not re.fullmatch(r"j_[a-z_0-9]+",k) or type(v) is not int or not -100 <= v <= 100 for k,v in p["weights"].items()):
        raise ValueError("invalid weights")
    return p

def run_path(root, run_id):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}",run_id):
        raise ValueError("invalid run ID")
    return pathlib.Path(root) / run_id

def validate_feedback(notes, parent):
    if not isinstance(notes,dict) or set(notes) - {"general","decisions"}:
        raise ValueError("feedback must contain general/decisions")
    general=notes.get("general","")
    rows=notes.get("decisions",[])
    if not isinstance(general,str) or not isinstance(rows,list):
        raise ValueError("bad feedback")
    seen=set()
    ids={r["i"] for r in parent["actions"]} if parent else set()
    for row in rows:
        if not isinstance(row,dict) or set(row)!={"i","note"} or type(row["i"]) is not int or row["i"] not in ids or row["i"] in seen or not isinstance(row["note"],str) or not row["note"].strip():
            raise ValueError("invalid/duplicate decision feedback")
        seen.add(row["i"])
    return {"general":general,"decisions":rows}

def public_state(g):
    return g.player_view(0x4A4F4B4552)

def choose(g,p,used,A,Illegal):
    phase=str(g.phase)
    legal=g.legal_actions()
    if phase=="blind_select":
        return A.SelectBlind(),"接受盲注",[]
    if phase=="round_eval":
        return A.CashOut(),"領取過關獎勵",[]
    if phase=="pack_opening":
        return A.SkipPack(),"基準戰術跳過卡包",[]
    if phase=="shop":
        weight=lambda c:p["weights"].get(c.key,5)
        shop=g.shop_jokers
        opts=[(weight(shop[a.shop_index]),a) for a in legal if isinstance(a,A.BuyCard) and shop[a.shop_index].key.startswith("j_")]
        if opts:
            w,a=max(opts,key=lambda t:t[0])
            c=shop[a.shop_index]
            if (w>=p["buy_threshold"] or len(g.jokers)<2) and (g.dollars-c.cost>=p["reserve"] or len(g.jokers)<2):
                return a,f"購入 {c.key}，權重 {w}",[]
        # Selling only if a visible replacement is affordable after sale.
        visible=[(weight(c),c) for c in shop if c.key.startswith("j_")]
        sells=[a for a in legal if isinstance(a,A.SellCard) and a.area=="jokers"]
        if len(g.jokers)>=5 and visible and sells:
            w,c=max(visible,key=lambda t:t[0])
            a=min(sells,key=lambda a:weight(g.jokers[a.card_index]))
            old=g.jokers[a.card_index]
            if w>=p["buy_threshold"] and w>weight(old) and w-weight(old)>=p["replace_margin"] and g.dollars+old.sell_cost-c.cost>=p["reserve"]:
                return a,f"出售 {old.key}，目標替換為 {c.key}",[]
        for a in legal:
            if isinstance(a,A.BuyAndUse) and shop[a.shop_index].key in p["planets"] and g.dollars-shop[a.shop_index].cost>=p["reserve"]:
                return a,"購買並使用設定的星球牌",[]
        for a in legal:
            if isinstance(a,A.Reroll) and used.get(g.round,0)<p["rerolls"] and g.dollars-public_state(g)["current_round"]["reroll_cost"]>=p["reserve"]:
                used[g.round]=used.get(g.round,0)+1
                return a,"在預算內刷新商店",[]
        return A.NextRound(),"保留資金，結束商店",[]
    if phase!="selecting_hand":
        raise RuntimeError("unsupported phase "+phase)
    n=len(g.hand)
    if any(c.face_down for c in g.hand):
        for k in range(min(5,n),0,-1):
            for ix in itertools.combinations(range(n),k):
                a=A.PlayHand(ix)
                if g.check(a) is None:
                    return a,"存在蓋牌，固定順序選擇合法牌；不讀牌面",[]
        raise RuntimeError("no legal face-down play")
    options=[]
    for k in range(1,min(n,5)+1):
        for ix in itertools.combinations(range(n),k):
            try:
                s=g.preview_play(ix,rolls="low")
            except Illegal:
                continue
            # Optional preference for Square Joker growth, not extra game score.
            bonus=p["prefer_four"] if k==4 and any(c.key=="j_square" for c in g.jokers) else 0
            options.append((s.total+bonus,s.total,k,ix,s.hand_type))
    if not options:
        raise RuntimeError("no legal play")
    options.sort(reverse=True)
    _,score,_,ix,hand=options[0]
    top=[{"indices":list(t[3]),"low_score":t[1],"hand":t[4],"policy_rank":t[0]} for t in options[:3]]
    needed=max(0,g.blind.chips-g.chips)/max(1,g.hands_left)
    discard=tuple(i for i in range(n) if i not in ix)[:5]
    if score<needed*p["discard_ratio"] and g.discards_left>0 and discard and g.check(A.Discard(discard)) is None:
        return A.Discard(discard),f"保留 {hand}；保守預估 {score}，每手需求 {needed:.0f}",top
    return A.PlayHand(ix),f"選擇戰術排名最高的 {hand}；保守預估 {score}",top

def replay(result,Game,A):
    if result.get("engine")!=ENGINE or result.get("wheel_sha256")!=WHEEL_SHA or result.get("schema")!=SCHEMA:
        raise ValueError("engine/schema mismatch")
    g=Game.new(back=result["deck"],stake=result["stake"],seed=result["seed"])
    g.record_scoring=True
    for i,row in enumerate(result["actions"],1):
        if row["i"]!=i or public_state(g)!=row["before"]:
            raise ValueError(f"before mismatch {i}")
        action=A.decode_action(row["action"])
        g.step(action)
        if g.state_hash()!=row["state_hash"] or public_state(g)!=row["after"]:
            raise ValueError(f"replay mismatch {i}")
        if isinstance(action,A.PlayHand):
            if row.get("score")!=dataclasses.asdict(g.last_score):
                raise ValueError(f"score mismatch {i}")
        elif "score" in row:
            raise ValueError(f"unexpected score {i}")
    if result["total_score"]!=sum(r["score"]["total"] for r in result["actions"] if "score" in r):
        raise ValueError("total score mismatch")
    if public_state(g)!=result["final"] or bool(g.won)!=result["won"]:
        raise ValueError("final mismatch")
    if result["complete"] and not (g.won or str(g.phase)=="game_over"):
        raise ValueError("not terminal")
    return True

def execute(args,Game,Illegal,A):
    folder=run_path(args.root,args.run_id)
    parent=None
    if args.parent:
        parent=read(run_path(args.root,args.parent)/"report.json")
        if not parent["complete"] or not parent["replay_verified"]:
            raise ValueError("parent not verified complete")
        replay(parent,Game,A)
    notes=validate_feedback(read(args.feedback) if args.feedback else {},parent)
    patch=read(args.patch) if args.patch else {}
    policy=policy_merge(parent["policy"] if parent else DEFAULT,patch)
    seed=args.seed or (parent["seed"] if parent else "LULUMI26")
    if not re.fullmatch(r"[A-Z1-9]{1,8}",seed):
        raise ValueError("seed must be 1–8 uppercase letters/digits 1–9")
    folder.parent.mkdir(parents=True,exist_ok=True)
    folder.mkdir()  # Never overwrite/retry an existing run ID.
    result={"schema":SCHEMA,"engine":ENGINE,"wheel_sha256":WHEEL_SHA,
        "upstream":UPSTREAM,"run_id":args.run_id,"parent":args.parent,
        "seed":seed,"deck":"b_red","stake":1,"policy":policy,"patch":patch,
        "feedback":notes,"complete":False,"replay_verified":False,"actions":[]}
    write(folder/"request.json",result)
    g=Game.new(back=result["deck"],stake=result["stake"],seed=seed)
    g.record_scoring=True
    used={}
    start=time.perf_counter()
    error=None
    try:
        with (folder/"actions.jsonl").open("x",encoding="utf-8") as journal:
            for i in range(1,args.max_actions+1):
                if g.won or str(g.phase)=="game_over": break
                before=public_state(g)
                a,why,options=choose(g,policy,used,A,Illegal)
                g.step(a)
                row={"i":i,"before":before,"action":A.encode_action(a),"reason":why,
                    "top_options":options,"after":public_state(g),"state_hash":g.state_hash()}
                if isinstance(a,A.PlayHand):
                    row["score"]=dataclasses.asdict(g.last_score)
                journal.write(serial(row)+"\n")
                journal.flush()
                result["actions"].append(row)
    except Exception as exc:
        error=f"{type(exc).__name__}: {exc}"
    result.update(final=public_state(g),won=bool(g.won),
        complete=not error and (g.won or str(g.phase)=="game_over"),
        error=error,elapsed_seconds=time.perf_counter()-start)
    result["total_score"]=sum(r["score"]["total"] for r in result["actions"] if "score" in r)
    try:
        result["replay_verified"]=replay(result,Game,A)
    except Exception as exc:
        result["error"]=(error or "")+"; replay: "+str(exc)
        result["complete"]=False
    write(folder/"report.json",result)
    print(serial({"run_id":args.run_id,"path":str(folder/"report.json"),
        "complete":result["complete"],"replay_verified":result["replay_verified"],
        "won":result["won"],"total_score":result["total_score"],
        "actions":len(result["actions"]),"ante":g.ante,"round":g.round,
        "error":result["error"],"elapsed_seconds":result["elapsed_seconds"]}))
    return 0 if result["complete"] and result["replay_verified"] else 2

def review(result):
    groups={}
    key=None
    for row in result["actions"]:
        v=row["before"]
        if key is None or row["action"][0]=="SelectBlind":
            game=row["after"]["game"] if row["action"][0]=="SelectBlind" else v["game"]
            key=f'Ante {game["ante"]} / Round {game["round"]}'
        groups.setdefault(key,[]).append({
            "i":row["i"],"phase":v["phase"],"action":row["action"],
            "reason":row["reason"],"score":row.get("score"),
            "cash_before":v["game"]["dollars"],"cash_after":row["after"]["game"]["dollars"],
            "top_options":row["top_options"]})
    return {"run_id":result["run_id"],"complete":result["complete"],
        "replay_verified":result["replay_verified"],"won":result["won"],
        "total_score":result["total_score"],"groups":groups,"policy":result["policy"]}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",default="private/full-runs")
    parser.add_argument("--wheel",help="pinned upstream Linux wheel or original artifact zip")
    sub=parser.add_subparsers(dest="cmd",required=True)
    p=sub.add_parser("run")
    p.add_argument("run_id");p.add_argument("--seed");p.add_argument("--parent")
    p.add_argument("--feedback");p.add_argument("--patch")
    p.add_argument("--max-actions",type=int,default=600)
    for cmd in ("review","verify"):
        p=sub.add_parser(cmd);p.add_argument("run_id")
    p=sub.add_parser("compare");p.add_argument("old");p.add_argument("new")
    a=parser.parse_args()
    if a.cmd=="review":
        print(serial(review(read(run_path(a.root,a.run_id)/"report.json"))));return 0
    if a.cmd=="compare":
        x,y=[read(run_path(a.root,i)/"report.json") for i in (a.old,a.new)]
        fields=("schema","engine","wheel_sha256","seed","deck","stake")
        comparable=all(x[k]==y[k] for k in fields) and all(r["complete"] and r["replay_verified"] for r in (x,y))
        print(serial({"comparable":comparable,"old":x["total_score"],"new":y["total_score"],
            "difference":y["total_score"]-x["total_score"] if comparable else None,
            "old_won":x["won"],"new_won":y["won"]}));return 0
    if not a.wheel: parser.error("--wheel is required for execution")
    if a.cmd=="run" and not 1<=a.max_actions<=2000: parser.error("invalid action cap")
    with tempfile.TemporaryDirectory(prefix="jackdaw-local-") as temp:
        Game,Illegal,A=install_local(a.wheel,pathlib.Path(temp))
        if a.cmd=="verify":
            r=read(run_path(a.root,a.run_id)/"report.json")
            replay(r,Game,A);print(serial({"run_id":a.run_id,"replay_verified":True,"complete":r["complete"]}));return 0
        return execute(a,Game,Illegal,A)

if __name__=="__main__":
    sys.exit(main())
