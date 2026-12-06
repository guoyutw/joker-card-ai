"""Local policy adapter for trial-003; original coach and Jackdaw unchanged."""
import sys, json, pathlib
root=pathlib.Path('/mnt/data/full-coach-16274785')
sys.path.insert(0,str(root/'full'))
import coach
original=coach.choose
baseline=coach.load_report(root/'private/full-runs/trial-001')['policy']
def choose(g,p,used,A,Illegal):
    v=coach.public_state(g)
    boss=v.get('blinds',{}).get('Boss',{}).get('key','unknown')
    ante=v['game']['ante']
    if ante==1:
        effective=baseline.copy()
        label='第一注生存優先，沿用基準策略'
    else:
        effective=p.copy()
        label='攻略策略'
        if v['game']['blind_on_deck']=='Boss' and v['phase']=='selecting_hand':
            effective['prefer_four']=0
            label='Boss 戰關閉四張牌養成偏好'
    a,reason,options=original(g,effective,used,A,Illegal)
    return a,f'[{label}；本注公開 Boss={boss}] {reason}',options
coach.choose=choose
if __name__=='__main__':
    sys.exit(coach.main())
