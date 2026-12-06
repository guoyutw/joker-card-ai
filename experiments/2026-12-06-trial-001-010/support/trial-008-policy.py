"""Trial 008: exact baseline until first boss is cleared, then existing Revenger policy; no other overrides."""
import sys, pathlib
root=pathlib.Path('/mnt/data/full-coach-16274785')
sys.path.insert(0,str(root/'full'))
import coach
original=coach.choose
baseline=coach.load_report(root/'private/full-runs/trial-001')['policy']
def choose(g,p,used,A,Illegal):
    v=coach.public_state(g)
    first=v['game']['ante']==1
    a,reason,options=original(g,baseline if first else p,used,A,Illegal)
    return a,('[第一個 Boss 前：基準策略] ' if first else '[第一個 Boss 後：既有攻略策略] ')+reason,options
coach.choose=choose
if __name__=='__main__': sys.exit(coach.main())
