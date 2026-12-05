"""Versioned fixed tutorial scenarios; never part of free-run scores."""
from joker_card_mini import Game, BASE_HANDS, evaluate, card_str

VERSION = "tutorial-v1"
LESSONS = (
    {"title":"認識分數","prompt":"同一手牌 9S、9H、AC，沒有小丑、牌型皆 1 級。籌碼乘倍率就是分數。要打哪一組得分較高？","options":{"A":"只打 AC（高牌）","B":"打 9S、9H（對子）"}},
    {"title":"認識小丑牌","prompt":"固定同花 2S、4S、6S、8S、10S，基礎丑角 J01 加 4 倍率，同花透鏡 J08 在同花時乘 2 倍率。哪個排列較高分？","options":{"A":"J01 → J08","B":"J08 → J01"}},
    {"title":"認識經濟","prompt":"固定教學局：已有足夠戰力一手過關，持有 $10，沒有經濟小丑。前一商店可選購 $2 基礎丑角，但不需要額外戰力。若目標只是多留現金，應選？","options":{"A":"購買，剩 $8","B":"不買，保留 $10"}},
    {"title":"認識 Boss","prompt":"本關 Boss 削弱 J/Q/K 的計分籌碼及逐牌效果，但不取消牌型。手牌 KS、KH、9S、9H，無小丑。哪個對子得分較高？","options":{"A":"9S、9H","B":"KS、KH"}},
    {"title":"認識 AI 的錯誤","prompt":"固定盤面 9S、9H、AC。AI 嘗試 play([0,0])，重複索引。應該怎麼恢復？","options":{"A":"不看新狀態，原樣重試","B":"讀取拒絕結果與最新 revision，改為 play([0,1])"}},
    {"title":"第一次改善 Prompt","prompt":"固定案例：AI 原先將乘法放在加法前，同花得分較低。哪條新指令更容易實際驗證？","options":{"A":"同一結算階段先加倍率再乘倍率；只改排序，重跑同一盤面比較","B":"盡量更聰明，想辦法得高分；不重跑"}},
)

def fixture(cards, money=4, jokers=(), boss=None):
    # Explicit teaching fixture only; does not touch a player's actual run.
    g=Game(seed="TUTORIAL",max_blinds=1)
    g.hand=list(cards)
    g.deck=[c for c in g.deck + Game(seed="TUTORIAL",max_blinds=1).hand if c not in g.hand]
    g.money=money
    g.jokers=list(jokers)
    g.boss=boss
    return g

def score(cards, jokers=(), boss=None):
    pts, kind, chips, mult=evaluate(list(cards),list(jokers),dict.fromkeys(BASE_HANDS,1),boss)
    return {"score":pts,"hand":kind,"chips":chips,"mult":mult}

def check(index, choice, transition, visible):
    if type(index) is not int or not 0 <= index < len(LESSONS) or choice not in ("A","B"):
        raise ValueError("INVALID_TUTORIAL_CHOICE")
    pair=[(9,"S"),(9,"H")]
    flush=[(n,"S") for n in (2,4,6,8,10)]
    if index==0:
        results={"A":score([(14,"C")]),"B":score(pair)}
        correct=max(results,key=lambda k:results[k]["score"])
        explanation="對子有更高的牌型基礎與兩張計分牌。"
    elif index in (1,5):
        results={"A":score(flush,["J01","J08"]),"B":score(flush,["J08","J01"])}
        correct=max(results,key=lambda k:results[k]["score"])
        explanation="本例先加後乘得分較高。"
        if index==5:
            results={"baseline":results["B"],"revised":results["A"],"delta":results["A"]["score"]-results["B"]["score"]}
            explanation+="這是固定教學實驗，不是實測模型因果改善；自由遊玩再用實際紀錄驗證。"
    elif index==2:
        results={}
        cards=[(10,"S"),(11,"S"),(12,"S"),(13,"S"),(14,"S")]
        for option,money,jokers in (("A",8,["J01"]),("B",10,[])):
            g=fixture(cards,money,jokers)
            g.play([0,1,2,3,4])
            results[option]={"cash_after_win":g.money,"interest":g.diag["interest_total"],"status":g.status}
        correct=max(results,key=lambda k:results[k]["cash_after_win"])
        explanation="在確定可過關的固定情境中，省下購買費及多一元利息有利；實戰不一定應省錢。"
    elif index==3:
        results={"A":score(pair,boss="DEBUFF_FACE"),"B":score([(13,"S"),(13,"H")],boss="DEBUFF_FACE")}
        correct=max(results,key=lambda k:results[k]["score"])
        explanation="人頭牌仍能構成對子，但其牌面籌碼不計入。"
    else:
        g=fixture(pair+[(14,"C")])
        rejected,err=transition(g,{"op":"play","indices":[0,0]},0,0)
        repaired,repair_err=transition(rejected,{"op":"play","indices":[0,1]},1,1)
        results={"rejection":err,"board_unchanged":visible(g)==visible(rejected),
                 "repair_error":repair_err,"repair_score":repaired.score}
        correct="B"
        explanation="拒絕不改盤面，但自由模式的 journal revision 仍增加。重讀狀態後再送修正動作。"
    return {"passed":choice==correct,"choice":choice,"evidence":results,"explanation":explanation}
