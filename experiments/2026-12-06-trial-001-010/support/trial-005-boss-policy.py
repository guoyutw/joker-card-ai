"""Local boss-aware adapter, no changes to original engine. Uses player-visible state only."""
import sys, pathlib
root=pathlib.Path('/mnt/data/full-coach-16274785')
sys.path.insert(0,str(root/'full'))
import coach
original=coach.choose
baseline=coach.load_report(root/'private/full-runs/trial-001')['policy']
# Single-hand power prioritization; no speculative cash generation or mult dependent on repeat hands.
burst={'j_square':55,'j_supernova':60,'j_blue_joker':55,'j_gros_michel':60,'j_cavendish':95,'j_stuntman':90,'j_mad':65,'j_trousers':65,'j_jolly':40,'j_crazy':25,'j_droll':30,'j_todo_list':0,'j_reserved_parking':0,'j_golden':0,'j_rocket':0,'j_cloud_9':0,'j_card_sharp':0,'j_banner':10,'j_mystic_summit':65,'j_half':25,'j_popcorn':65,'j_ice_cream':60,'j_abstract':70,'j_joker':40,'j_misprint':45,'j_even_steven':60,'j_odd_todd':45,'j_duo':90,'j_trio':80,'j_order':80,'j_tribe':80,'j_blackboard':80,'j_blueprint':90,'j_brainstorm':90,'j_bull':80,'j_bootstraps':75,'j_fibonacci':65,'j_raised_fist':45,'j_hanging_chad':55,'j_photograph':55,'j_wrathful_joker':30,'j_lusty_joker':30,'j_greedy_joker':30,'j_gluttenous_joker':30}
def choose(g,p,used,A,Illegal):
    v=coach.public_state(g); boss=v['blinds']['Boss']['key']; ante=v['game']['ante']; phase=v['phase']
    q=baseline.copy() if ante==1 else p.copy(); label='基準生存' if ante==1 else '攻略策略'
    if ante>1 and phase=='selecting_hand' and v['game']['blind_on_deck']=='Boss':
        q['prefer_four']=0
    if boss=='bl_needle' and phase=='shop':
        q.update(reserve=0 if v['game']['blind_on_deck']=='Boss' else 15,rerolls=4 if v['game']['blind_on_deck']=='Boss' else 1,replace_margin=8,buy_threshold=35,weights={**q['weights'],**burst,'j_clever':85,'j_mad':85,'j_crazy':5,'j_wrathful_joker':10,'j_smiley':10,'j_duo':95,'j_ice_cream':80},planets=['c_uranus'])
        label='預備 Needle 單手爆發：允許花費本金，換掉經濟牌並提升傷害'
    if boss=='bl_needle' and phase=='selecting_hand' and v['game']['blind_on_deck']=='Boss':
        q.update(prefer_four=0,discard_ratio=1.0); label='Needle 單手門檻優先'
    a,reason,options=original(g,q,used,A,Illegal)
    return a,f'[{label}；公開 Boss={boss}] {reason}',options
coach.choose=choose
if __name__=='__main__': sys.exit(coach.main())
