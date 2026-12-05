"""Local, replayable learning runs for Joker Card Mini. No network or solver."""
import argparse
import copy
import hashlib
import json
import os
import re
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path
from datetime import datetime, timezone

from joker_card_mini import Game, BASE_HANDS, BLINDS, JOKERS

ROOT = Path(__file__).resolve().parent
RUNS = ROOT / "runs"
SCHEMA = 2
TUTORIAL_PATH = ROOT / "private" / "tutorial.json"
RULESET = "mini-v0.1"
MAX_EVENTS = 500
ENGINE_HASH = hashlib.sha256((ROOT / "joker_card_mini.py").read_bytes().replace(b"\r\n", b"\n")).hexdigest()
RUNTIME = ".".join(map(str, sys.version_info[:2]))

class RunError(ValueError):
    pass

def utc():
    return datetime.now(timezone.utc).isoformat()

def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def path_for(run_id):
    if not isinstance(run_id, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", run_id):
        raise RunError("INVALID_RUN_ID")
    return RUNS / (run_id + ".json")

@contextmanager
def writer(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = path.with_suffix(".lock")
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        raise RunError("RUN_LOCKED: reconcile existing writer; do not delete a live lock")
    os.close(fd)
    try:
        yield
    finally:
        lock.unlink()

def save(path, doc):
    fd, tmp = tempfile.mkstemp(prefix=path.stem + "-", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2, allow_nan=False)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def visible(g):
    s = json.loads(g.state())
    # Correct the original UI's stale boss preview without changing the game.
    upcoming = g.blind_idx + (g.phase == "SHOP")
    boss_idx = (upcoming // 3) * 3 + 2
    s["next_boss"] = BLINDS[boss_idx][4] if g.phase != "FINISHED" and boss_idx < g.max_blinds else None
    s.pop("boss_this_ante", None)
    s["levels"] = dict(g.levels)
    s["legal_actions"] = []
    if g.phase == "PLAY":
        s["legal_actions"] = ["play"] + (["discard"] if g.discards_left else [])
    elif g.phase == "SHOP":
        s["legal_actions"] = ["next_blind"]
        if len(g.jokers) < 5 and any(g.money >= JOKERS[j][1] for j in g.shop_jokers):
            s["legal_actions"].append("buy_joker")
        if g.shop_planet and g.money >= 3:
            s["legal_actions"].append("buy_planet")
        if g.jokers:
            s["legal_actions"].extend(["sell_joker", "reorder_jokers"])
        if g.money >= g.reroll_cost:
            s["legal_actions"].append("reroll")
    return s

def indices(value, size, minimum=1, maximum=5):
    return (type(value) is list and minimum <= len(value) <= maximum
            and all(type(i) is int and 0 <= i < size for i in value)
            and len(set(value)) == len(value))

def apply(g, action):
    if not isinstance(action, dict) or type(action.get("op")) is not str:
        raise RunError("INVALID_ACTION")
    op = action["op"]
    params = {"play":"indices", "discard":"indices", "buy_joker":"index",
              "sell_joker":"slot", "reorder_jokers":"order",
              "buy_planet":None, "reroll":None, "next_blind":None}
    if op not in params:
        raise RunError("UNKNOWN_ACTION")
    param = params[op]
    if set(action) != ({"op", param} if param else {"op"}):
        raise RunError("INVALID_FIELDS")
    if op not in visible(g)["legal_actions"]:
        raise RunError("ACTION_UNAVAILABLE")
    if op in ("play", "discard"):
        if not indices(action[param], len(g.hand)):
            raise RunError("INVALID_INDICES")
    elif op in ("buy_joker", "sell_joker"):
        i = action[param]
        size = len(g.shop_jokers) if op == "buy_joker" else len(g.jokers)
        if type(i) is not int or not 0 <= i < size:
            raise RunError("INVALID_INDEX")
        if op == "buy_joker" and g.money < JOKERS[g.shop_jokers[i]][1]:
            raise RunError("INSUFFICIENT_MONEY")
    elif op == "reorder_jokers":
        n = len(g.jokers)
        if not indices(action[param], n, n, n):
            raise RunError("INVALID_ORDER")
    method = getattr(g, op)
    if param:
        method(action[param])
    else:
        method()

def transition(g, action, expected, revision):
    if type(expected) is not int or expected != revision:
        return g, "STALE_REVISION"
    # A rejected action cannot mutate the real game, even if engine validation fails.
    candidate = copy.deepcopy(g)
    try:
        apply(candidate, action)
    except RunError as e:
        return g, str(e)
    return candidate, None

def create(run_id, seed, max_blinds, version, playbook, model="unknown"):
    path = path_for(run_id)
    if not tutorial_state()["complete"]:
        raise RunError("TUTORIAL_REQUIRED: run tutorial first")
    if type(max_blinds) is not int or not 1 <= max_blinds <= len(BLINDS):
        raise RunError("INVALID_LENGTH")
    if not isinstance(seed, str) or not 1 <= len(seed) <= 128:
        raise RunError("INVALID_SEED")
    if not isinstance(version, str) or not 1 <= len(version) <= 80:
        raise RunError("INVALID_VERSION")
    if not isinstance(model, str) or not 1 <= len(model) <= 200:
        raise RunError("INVALID_MODEL")
    if not isinstance(playbook, str) or len(playbook.encode("utf-8")) > 32000:
        raise RunError("INVALID_PLAYBOOK")
    with writer(path):
        if path.exists():
            raise RunError("RUN_EXISTS: resume this run or choose a different ID")
        g = Game(seed=seed, max_blinds=max_blinds)
        doc = {"schema":SCHEMA,"ruleset":RULESET,"engine_sha256":ENGINE_HASH,
               "python":RUNTIME,"run_id":run_id,"seed":seed,"max_blinds":max_blinds,
               "playbook_version":version,"playbook":playbook,"playbook_sha256":digest(playbook),
               "model_self_reported":model,"created_at":utc(),"initial":visible(g),"events":[]}
        save(path, doc)
    return current(doc, g)

def load(run_id):
    path = path_for(run_id)
    if not path.is_file():
        raise RunError("RUN_NOT_FOUND")
    doc = json.loads(path.read_text(encoding="utf-8"))
    if (doc["schema"],doc["ruleset"],doc["engine_sha256"],doc["python"],doc["run_id"]) != (SCHEMA,RULESET,ENGINE_HASH,RUNTIME,run_id):
        raise RunError("INCOMPATIBLE_RUN")
    if digest(doc["playbook"]) != doc["playbook_sha256"]:
        raise RunError("PLAYBOOK_MISMATCH")
    if len(doc["events"]) > MAX_EVENTS:
        raise RunError("EVENT_LIMIT")
    g = Game(seed=doc["seed"], max_blinds=doc["max_blinds"])
    if visible(g) != doc["initial"]:
        raise RunError("REPLAY_INITIAL_MISMATCH")
    for i, e in enumerate(doc["events"]):
        if e["revision"] != i+1 or e["before"] != visible(g):
            raise RunError("REPLAY_BEFORE_MISMATCH")
        g, error = transition(g, e["action"], e["expected_revision"], i)
        if (e["error"] != error or e["accepted"] != (error is None)
                or e["after"] != visible(g)):
            raise RunError("REPLAY_AFTER_MISMATCH")
    return doc, g

def current(doc, g):
    return {"run_id":doc["run_id"],"ruleset":doc["ruleset"],"seed":doc["seed"],
            "playbook_version":doc["playbook_version"],"playbook_sha256":doc["playbook_sha256"],
            "revision":len(doc["events"]),"state":visible(g)}

def act(run_id, expected, action):
    # Normalize to the exact JSON value that will be replayed.
    action = json.loads(json.dumps(action, allow_nan=False))
    expected = json.loads(json.dumps(expected, allow_nan=False))
    path = path_for(run_id)
    with writer(path):
        doc, g = load(run_id)
        n = len(doc["events"])
        if g.phase == "FINISHED":
            raise RunError("RUN_FINISHED: completed records are frozen")
        if n >= MAX_EVENTS:
            raise RunError("EVENT_LIMIT: report partial run")
        before = visible(g)
        g, error = transition(g, action, expected, n)
        e = {"revision":n+1,"expected_revision":expected,"at":utc(),"action":action,
             "accepted":error is None,"error":error,"before":before,"after":visible(g)}
        doc["events"].append(e)
        save(path, doc)
    return dict(current(doc,g), accepted=e["accepted"], error=error)

def report(run_id):
    doc, g = load(run_id)
    events = doc["events"]
    accepted = [e for e in events if e["accepted"]]
    plays = [e for e in accepted if e["action"]["op"] == "play"]
    scores = {}
    for e in plays:
        blind = e["before"]["blind"]
        scores[blind] = int(e["after"]["score"].split("/")[0])
    cleared = sum(int(e["after"]["score"].split("/")[0]) >= int(e["after"]["score"].split("/")[1])
                  for e in plays)
    engine = json.loads(g.report())
    # These are local scoring comparisons, not evidence of bad strategy.
    for k, new in (("play_score_loss","play_score_gap_fixed_order"),
                   ("order_score_loss","order_score_gap_fixed_play"),
                   ("play_efficiency","play_score_ratio_fixed_order"),
                   ("order_efficiency","order_score_ratio_fixed_play")):
        engine[new] = engine.pop(k)
    return {**current(doc,g),"model_self_reported":doc["model_self_reported"],
            "engine_sha256":doc["engine_sha256"],"python":doc["python"],
            "max_blinds":doc["max_blinds"],"complete":g.status != "RUNNING","result":g.status,
            "cleared_blinds":cleared,"total_score":sum(scores.values()),
            "blind_scores":scores,"recorded_action_attempts":len(events),
            "accepted_actions":len(accepted),"rejected_actions":len(events)-len(accepted),
            "rejections":[{"revision":e["revision"],"action":e["action"],"error":e["error"]} for e in events if not e["accepted"]],
            "engine_report":engine,
            "limits":"Local replay, not anti-cheat. Action attempts are not total tool calls. Score gaps are one-step comparisons, not causal losses. Card order is not exhaustively optimized."}

def compare(first, second):
    a,b=report(first),report(second)
    same = all(a[k]==b[k] for k in ("ruleset","engine_sha256","python","seed","max_blinds"))
    fields=("cleared_blinds","total_score","recorded_action_attempts","rejected_actions")
    return {"first":{k:a[k] for k in ("run_id","playbook_version","playbook_sha256","complete","result","seed","max_blinds","model_self_reported",*fields)},
            "second":{k:b[k] for k in ("run_id","playbook_version","playbook_sha256","complete","result","seed","max_blinds","model_self_reported",*fields)},
            "same_scenario":same,"both_complete":a["complete"] and b["complete"],
            "delta":{k:b[k]-a[k] for k in fields} if same and a["complete"] and b["complete"] else None,
            "caution":"Same seed does not imply identical later draws (shared RNG); one run cannot establish causal improvement. Model labels are self-reported."}

def tutorial_load():
    from tutorial import VERSION, LESSONS, check
    doc = (json.loads(TUTORIAL_PATH.read_text(encoding="utf-8"))
           if TUTORIAL_PATH.exists() else {"version":VERSION,"events":[]})
    if doc["version"] != VERSION:
        raise RunError("INCOMPATIBLE_TUTORIAL")
    if type(doc["events"]) is not list or len(doc["events"]) > MAX_EVENTS:
        raise RunError("TUTORIAL_EVENT_LIMIT")
    step=0
    for i,e in enumerate(doc["events"]):
        if step >= len(LESSONS) or e["revision"] != i+1 or e["lesson"] != step+1:
            raise RunError("TUTORIAL_REPLAY_MISMATCH")
        result=check(step,e["choice"],transition,visible)
        if result != e["result"]:
            raise RunError("TUTORIAL_REPLAY_MISMATCH")
        step+=int(result["passed"])
    return doc,step

def tutorial_view(doc,step):
    from tutorial import LESSONS
    return {"version":doc["version"],"revision":len(doc["events"]),
            "completed":step,"total":len(LESSONS),"complete":step==len(LESSONS),
            "lesson":None if step==len(LESSONS) else {"number":step+1,**LESSONS[step]}}

def tutorial_state():
    return tutorial_view(*tutorial_load())

def tutorial_answer(expected,choice):
    from tutorial import LESSONS, check
    with writer(TUTORIAL_PATH):
        doc,step=tutorial_load()
        if type(expected) is not int or expected!=len(doc["events"]):
            raise RunError("STALE_TUTORIAL_REVISION")
        if step==len(LESSONS):
            raise RunError("TUTORIAL_COMPLETE")
        if len(doc["events"])>=MAX_EVENTS:
            raise RunError("TUTORIAL_EVENT_LIMIT")
        result=check(step,choice,transition,visible)
        doc["events"].append({"revision":expected+1,"lesson":step+1,
                              "choice":choice,"result":result})
        save(TUTORIAL_PATH,doc)
        return {**tutorial_view(doc,step+int(result["passed"])),"feedback":result}

def records():
    # Local personal records only; never mix different scenarios or incomplete runs.
    groups={}
    skipped=[]
    for path in sorted(RUNS.glob("*.json")):
        try:
            r=report(path.stem)
        except (OSError,ValueError,KeyError,TypeError) as e:
            skipped.append({"run_id":path.stem,"error":str(e)})
            continue
        if not r["complete"]:
            continue
        key=(r["seed"],r["max_blinds"])
        entry={k:r[k] for k in ("run_id","result","cleared_blinds","total_score",
                                 "playbook_version","playbook_sha256","model_self_reported")}
        group=groups.setdefault(key,[])
        group.append(entry)
    return {"ruleset":RULESET,"engine_sha256":ENGINE_HASH,"python":RUNTIME,
            "scenarios":[{"seed":seed,"max_blinds":length,
                          "personal_best":max(rows,key=lambda r:(r["cleared_blinds"],r["total_score"])),
                          "completed_runs":rows} for (seed,length),rows in groups.items()],
            "skipped":skipped,"caution":"Cleared blinds first, score second; local records only."}

def emit(result):
    # Keep Chinese readable where the output stream supports it.
    raw=json.dumps(result,ensure_ascii=False,allow_nan=False)
    try:
        raw.encode(sys.stdout.encoding or "utf-8")
    except UnicodeEncodeError:
        raw=json.dumps(result,ensure_ascii=True,allow_nan=False)
    print(raw)

def main():
    # CLI JSON is UTF-8 even when Windows redirects stdout using a legacy code page.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    start=sub.add_parser("start")
    start.add_argument("run_id"); start.add_argument("--seed",default="TRIAL01")
    start.add_argument("--blinds",type=int,default=6); start.add_argument("--version",default="baseline")
    start.add_argument("--playbook-file",type=Path); start.add_argument("--model",default="unknown")
    for name in ("state","act","report","history","playbook"):
        cmd=sub.add_parser(name); cmd.add_argument("run_id")
        if name=="act":
            cmd.add_argument("--revision",type=int,required=True)
            actions=cmd.add_mutually_exclusive_group(required=True)
            actions.add_argument("--action"); actions.add_argument("--action-file",type=Path)
    comp=sub.add_parser("compare"); comp.add_argument("first"); comp.add_argument("second")
    sub.add_parser("tutorial")
    lesson=sub.add_parser("tutorial-answer")
    lesson.add_argument("--revision",type=int,required=True)
    lesson.add_argument("--choice",choices=["A","B"],required=True)
    sub.add_parser("records")
    a=p.parse_args()
    try:
        if a.cmd=="tutorial":
            result=tutorial_state()
        elif a.cmd=="tutorial-answer":
            result=tutorial_answer(a.revision,a.choice)
        elif a.cmd=="records":
            result=records()
        elif a.cmd=="start":
            pb=a.playbook_file.read_text(encoding="utf-8-sig") if a.playbook_file else ""
            result=create(a.run_id,a.seed,a.blinds,a.version,pb,a.model)
        elif a.cmd=="act":
            raw=a.action_file.read_text(encoding="utf-8-sig") if a.action_file else a.action
            result=act(a.run_id,a.revision,json.loads(raw))
        elif a.cmd=="report":
            result=report(a.run_id)
        elif a.cmd=="compare":
            result=compare(a.first,a.second)
        else:
            doc,g=load(a.run_id)
            if a.cmd=="history":
                result={"run_id":a.run_id,"events":doc["events"]}
            elif a.cmd=="playbook":
                result={"version":doc["playbook_version"],"sha256":doc["playbook_sha256"],"text":doc["playbook"]}
            else:
                result=current(doc,g)
        emit(result)
        return 2 if result.get("accepted") is False else 0
    except (RunError,OSError,ValueError,KeyError,TypeError) as e:
        emit({"error":str(e)})
        return 2

if __name__=="__main__":
    sys.exit(main())
