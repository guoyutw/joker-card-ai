"""Independent full-engine candidate. No network, no model API, no mini migration."""
import argparse
import dataclasses
import hashlib
import itertools
import json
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
WHEEL_URL = "https://github.com/TylerFlar/jackdaw-balatro/releases/download/v1.3.0/" + WHEEL
SCHEMA = 2
DEFAULT_ROOT = pathlib.Path(__file__).resolve().parent.parent / "private" / "full-runs"
DEFAULT = {
    "reserve": 0, "rerolls": 1, "replace_margin": 8,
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
    data = serial(obj) + "\n"
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
            temp = pathlib.Path(f.name)
            f.write(data)
        temp.replace(path)
    finally:
        if temp is not None and temp.exists():
            temp.unlink()

def checked_wheel(path):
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
    return data

def install_local(path, directory):
    if sys.version_info < (3,12) or platform.python_implementation() != "CPython" or platform.system() != "Linux" or platform.machine() != "x86_64":
        raise RuntimeError("Candidate supports CPython 3.12+ Linux x86_64 only")
    data = checked_wheel(path)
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
    if not isinstance(patch, dict) or set(patch) - (set(DEFAULT) | {"planets_add","planets_remove"}):
        raise ValueError("unknown policy field")
    if "planets" in patch and ({"planets_add","planets_remove"} & set(patch)):
        raise ValueError("use explicit replacement OR add/remove planets")
    p = json.loads(serial(base))
    for k,v in patch.items():
        if k == "weights":
            if not isinstance(v,dict): raise ValueError("weights must be object")
            p[k].update(v)
        elif k not in ("planets_add","planets_remove"): p[k] = v
    for k in ("planets_add","planets_remove"):
        v=patch.get(k,[])
        if not isinstance(v,list) or any(not isinstance(x,str) or not re.fullmatch(r"c_[a-z_]+",x) for x in v):
            raise ValueError("invalid "+k)
    if set(patch.get("planets_add",[])) & set(patch.get("planets_remove",[])):
        raise ValueError("conflicting planet edits")
    if "planets" not in patch:
        p["planets"]=list(dict.fromkeys([*p["planets"],*patch.get("planets_add",[])]))
        p["planets"]=[x for x in p["planets"] if x not in patch.get("planets_remove",[])]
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
    v=public_state(g)
    phase=v["phase"]
    legal=g.legal_actions()
    cash=v["game"]["dollars"]
    round_no=v["game"]["round"]
    held=v["jokers"]
    if phase=="blind_select":
        return A.SelectBlind(),"接受盲注",[]
    if phase=="round_eval":
        return A.CashOut(),"領取過關獎勵",[]
    if phase=="pack_opening":
        return A.SkipPack(),"基準戰術跳過卡包",[]
    if phase=="shop":
        weight=lambda c:p["weights"].get(c.get("key",""),5)
        shop=v["shop"]["jokers"]
        def acceptable(c):
            return c.get("key","").startswith("j_") and weight(c)>=p["buy_threshold"]
        opts=[(weight(shop[a.shop_index]),a) for a in legal if isinstance(a,A.BuyCard)
              and acceptable(shop[a.shop_index]) and cash-shop[a.shop_index]["cost"]>=p["reserve"]]
        if opts:
            w,a=max(opts,key=lambda t:t[0])
            c=shop[a.shop_index]
            return a,f'購入 {c["key"]}，權重 {w}',[]
        # A negative joker does not free a net slot when sold; never sell one here.
        def normal(c):
            ed=c.get("edition")
            return not ed or (isinstance(ed,str) and ed.lower()!="negative")
        visible=[(weight(c),c) for c in shop if acceptable(c)]
        sells=[a for a in legal if isinstance(a,A.SellCard) and a.area=="jokers"
               and not held[a.card_index].get("face_down") and normal(held[a.card_index])]
        if len(held)>=v["game"]["joker_slots"] and visible and sells and not any(c.get("face_down") for c in held):
            w,c=max(visible,key=lambda t:t[0])
            a=min(sells,key=lambda a:weight(held[a.card_index]))
            old=held[a.card_index]
            if w>weight(old) and w-weight(old)>=p["replace_margin"] and cash+old["sell_cost"]-c["cost"]>=p["reserve"]:
                return a,f'出售 {old["key"]}，目標替換為 {c["key"]}',[]
        for a in legal:
            if isinstance(a,A.BuyAndUse) and shop[a.shop_index].get("key") in p["planets"] and cash-shop[a.shop_index]["cost"]>=p["reserve"]:
                return a,"購買並使用設定的星球牌",[]
        for a in legal:
            if isinstance(a,A.Reroll) and used.get(round_no,0)<p["rerolls"] and cash-v["current_round"]["reroll_cost"]>=p["reserve"]:
                used[round_no]=used.get(round_no,0)+1
                return a,"在預算內刷新商店",[]
        return A.NextRound(),"保留資金，結束商店",[]
    if phase!="selecting_hand":
        raise RuntimeError("unsupported phase "+phase)
    n=len(v["hand"])
    if any(c.get("face_down") for c in v["hand"]+held):
        for k in range(min(5,n),0,-1):
            for ix in itertools.combinations(range(n),k):
                a=A.PlayHand(ix)
                if g.check(a) is None:
                    return a,"存在蓋牌，固定順序選擇合法牌；不讀牌面",[]
        raise RuntimeError("no legal face-down play")
    # Rebuild only from player-visible information. No live RNG/seed/draw-order
    # is passed to the estimate. Hidden counters in the shadow can differ.
    shadow=type(g).from_player_view(v,seed="COACH1")
    options=[]
    for k in range(1,min(n,5)+1):
        for ix in itertools.combinations(range(n),k):
            try:
                if g.check(A.PlayHand(ix)) is not None:
                    continue
                s=shadow.preview_play(ix,rolls="low")
            except Illegal:
                continue
            # Optional preference for Square Joker growth, not extra game score.
            bonus=p["prefer_four"] if k==4 and any(c.get("key")=="j_square" for c in held) else 0
            options.append((s.total+bonus,s.total,k,ix,s.hand_type))
    if not options:
        raise RuntimeError("no legal play")
    options.sort(reverse=True)
    remaining=max(0,v["blind"]["chips"]-v["game"]["chips"])
    hands_left=v["current_round"]["hands_left"]
    needed=remaining/max(1,hands_left)
    # If a preview can close the blind, avoid losing it to an optional growth preference.
    wins=[t for t in options if t[1]>=remaining]
    chosen=(wins or options)[0]
    _,score,_,ix,hand=chosen
    top=[{"indices":list(t[3]),"low_score":t[1],"hand":t[4],"policy_rank":t[0]} for t in options[:3]]
    discard=tuple(i for i in range(n) if i not in ix)[:5]
    if not wins and max(t[1] for t in options)<needed*p["discard_ratio"] and v["current_round"]["discards_left"]>0 and discard and g.check(A.Discard(discard)) is None:
        return A.Discard(discard),f"保留 {hand}；可見盤面估分 {score}，每手需求 {needed:.0f}",top
    return A.PlayHand(ix),f"選擇 {hand}；可見盤面估分 {score}",top

def replay(result,Game,A):
    if result.get("engine")!=ENGINE or result.get("wheel_sha256")!=WHEEL_SHA or result.get("schema")!=SCHEMA or result.get("upstream")!=UPSTREAM:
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

class RunUnknown(Exception):
    def __init__(self, folder):
        self.folder=folder

def load_report(folder):
    folder=pathlib.Path(folder)
    p=folder/"report.json"
    if not p.is_file():
        if folder.exists():
            raise RunUnknown(folder)
        raise ValueError("run not found: "+folder.name)
    result=read(p)
    journal=folder/"actions.jsonl"
    if not journal.is_file() or [json.loads(l) for l in journal.read_text(encoding="utf-8").splitlines()]!=result["actions"]:
        raise ValueError("report and action journal disagree")
    request=read(folder/"request.json")
    for key in ("run_id","parent","schema","engine","upstream","wheel_sha256","seed","deck","stake","policy","patch","feedback"):
        if request.get(key)!=result.get(key):
            raise ValueError("request/report mismatch: "+key)
    if result["run_id"]!=folder.name:
        raise ValueError("run ID mismatch")
    return result

def unknown_summary(folder):
    journal=folder/"actions.jsonl"
    count=0
    if journal.is_file():
        for line in journal.read_text(encoding="utf-8").splitlines():
            try: json.loads(line); count+=1
            except ValueError: break
    return {"status":"UNKNOWN","run_id":folder.name,"journaled_actions":count,"complete":False,"error":"missing final report; do not retry same ID"}

def execute(args,Game,Illegal,A):
    folder=run_path(args.root,args.run_id)
    parent=None
    if args.parent:
        parent=load_report(run_path(args.root,args.parent))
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
    if not error and not (g.won or str(g.phase)=="game_over"):
        error="ACTION_CAP_REACHED"
    result.update(final=public_state(g),won=bool(g.won),
        complete=not error and (g.won or str(g.phase)=="game_over"),
        error=error,elapsed_seconds=time.perf_counter()-start)
    result["total_score"]=sum(r["score"]["total"] for r in result["actions"] if "score" in r)
    try:
        result["replay_verified"]=replay(result,Game,A)
    except Exception as exc:
        result["error"]=((error+"; ") if error else "")+"replay: "+str(exc)
        result["complete"]=False
    write(folder/"report.json",result)
    print(serial({"run_id":args.run_id,"path":str(folder/"report.json"),
        "complete":result["complete"],"replay_verified":result["replay_verified"],
        "won":result["won"],"total_score":result["total_score"],
        "actions":len(result["actions"]),"ante":g.ante,"round":g.round,
        "error":result["error"],"elapsed_seconds":result["elapsed_seconds"]}))
    return 0 if result["complete"] and result["replay_verified"] else 2

def board(v):
    def card(c):
        if c.get("face_down"): return {"face_down":True}
        return {k:c[k] for k in ("key","front","edition","seal","debuff","forced","cost","sell_cost","ability","stickers") if k in c and c[k] is not None}
    b=v.get("blind") or {}
    g=v["game"]; cr=v.get("current_round",{})
    shop=v.get("shop") or {}
    return {"blind":b.get("name"),"target":b.get("chips"),"chips":g.get("chips"),
            "dollars":g["dollars"],"hands_left":cr.get("hands_left"),"discards_left":cr.get("discards_left"),
            "hand":[card(c) for c in v.get("hand",[])],"jokers":[card(c) for c in v.get("jokers",[])],
            "shop":{k:[card(c) for c in shop.get(k,[])] for k in ("jokers","vouchers","boosters")} if shop else None}

def review(result, group=None, summary=False):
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
            "top_options":row["top_options"],"board":board(v),
            "result_board":board(row["after"])})
    overview={k:{"count":len(rows),"first_i":rows[0]["i"],"last_i":rows[-1]["i"],
        "score":sum((r["score"] or {}).get("total",0) for r in rows)} for k,rows in groups.items()}
    if group is not None:
        if group not in groups: raise ValueError("unknown group")
        groups={group:groups[group]}
    elif summary:
        groups={}
    return {**{k:result.get(k) for k in ("run_id","seed","parent","patch","feedback","error","complete","replay_verified","won","total_score","policy")},
        "overview":overview,"groups":groups}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",default=str(DEFAULT_ROOT))
    parser.add_argument("--wheel",help="pinned upstream Linux wheel or original artifact zip")
    sub=parser.add_subparsers(dest="cmd",required=True)
    p=sub.add_parser("run")
    p.add_argument("run_id");p.add_argument("--seed");p.add_argument("--parent")
    p.add_argument("--feedback");p.add_argument("--patch")
    p.add_argument("--max-actions",type=int,default=600)
    for cmd in ("review","verify"):
        p=sub.add_parser(cmd);p.add_argument("run_id")
        if cmd=="review":
            p.add_argument("--group");p.add_argument("--summary",action="store_true")
    p=sub.add_parser("compare");p.add_argument("old");p.add_argument("new")
    a=parser.parse_args()
    if a.cmd=="review":
        print(serial(review(load_report(run_path(a.root,a.run_id)),a.group,a.summary)));return 0
    if a.cmd=="compare":
        x,y=[load_report(run_path(a.root,i)) for i in (a.old,a.new)]
        fields=("schema","engine","upstream","wheel_sha256","seed","deck","stake")
        comparable=all(x[k]==y[k] for k in fields) and all(r["complete"] and r["replay_verified"] for r in (x,y))
        print(serial({"comparable":comparable,"old":x["total_score"],"new":y["total_score"],
            "difference":y["total_score"]-x["total_score"] if comparable else None,
            "old_won":x["won"],"new_won":y["won"],
            "old_ante":x["final"]["game"]["ante"],"new_ante":y["final"]["game"]["ante"],
            "old_round":x["final"]["game"]["round"],"new_round":y["final"]["game"]["round"],
            "verification":"saved local replay flags; use verify for fresh replay"}));return 0
    if not a.wheel: parser.error("--wheel is required for execution")
    if a.cmd=="run" and not 1<=a.max_actions<=2000: parser.error("invalid action cap")
    with tempfile.TemporaryDirectory(prefix="jackdaw-local-") as temp:
        Game,Illegal,A=install_local(a.wheel,pathlib.Path(temp))
        if a.cmd=="verify":
            r=load_report(run_path(a.root,a.run_id))
            replay(r,Game,A);print(serial({"run_id":a.run_id,"replay_verified":True,"complete":r["complete"]}));return 0
        return execute(a,Game,Illegal,A)

if __name__=="__main__":
    try:
        sys.exit(main())
    except RunUnknown as exc:
        print(serial(unknown_summary(exc.folder)))
        sys.exit(2)
    except Exception as exc:
        print(serial({"status":"HOLD","error":f"{type(exc).__name__}: {exc}"}))
        sys.exit(2)
