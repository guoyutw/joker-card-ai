"""Local trial 010 policy. Only public views and legal actions; no future RNG.
Baseline unchanged through first boss payout. Adapter, not engine modification.
"""
import sys,pathlib,itertools,statistics,json
root=pathlib.Path('/mnt/data/full-coach-16274785')
sys.path.insert(0,str(root/'full'))
import coach
original=coach.choose
baseline=coach.load_report(root/'private/full-runs/trial-001')['policy']
# Economy cards with passive or implemented active payout behavior.
passive={'j_golden','j_cloud_9','j_rocket','j_to_the_moon','j_satellite'}
econ=passive|{'j_todo_list'}
core={'j_square','j_trousers','j_supernova','j_green_joker','j_ride_the_bus','j_runner','j_castle','j_bull','j_bootstraps','j_hologram','j_constellation'}
mult={'j_cavendish','j_card_sharp','j_blackboard','j_duo','j_tribe','j_order','j_trio','j_constellation','j_hologram','j_stencil','j_vampire','j_blueprint','j_brainstorm'}
# Cards that scale via pairs or four-card plays are especially valuable.
def choose(g,p,used,A,Illegal):
    v=coach.public_state(g); game=v['game']; ante=game['ante']; phase=v['phase']; held=v['jokers']; keys={c.get('key') for c in held}; cash=game['dollars']; blind=v.get('blind') or {}; boss=v['blinds']['Boss']; legal=g.legal_actions(); cr=v['current_round']
    hist=used.setdefault('observed_scores',[]); count=game['hands_played']; last=v.get('last_score')
    if last and count!=used.get('last_count'):
        hist.append((last['total'],last['hand_type']));used['last_count']=count
    if phase=='round_eval':
        used['last_round']=(game['chips'],blind.get('chips',0),cr['hands_left'])
    if ante==1 or (ante==2 and phase=='round_eval' and game['round']==3):
        a,r,t=original(g,baseline,used,A,Illegal);return a,'[首 Boss 基準] '+r,t
    recent=[s for s,h in hist[-6:] if s>0]; typical=statistics.median(recent) if recent else 0
    boss_hands=1 if boss['key']=='bl_needle' else 4
    target=boss['chips']/boss_hands
    pair_main=v['hands']['Two Pair']['played']>=4 and ('j_square' in keys or 'j_trousers' in keys or 'j_supernova' in keys)
    last_round=used.get('last_round',(0,0,0))
    # One-hand boss requires actual single-hand evidence rather than total score.
    secure=len(keys-econ)>=2 and (typical>=target*1.15 or (boss_hands>1 and last_round[2]>=2 and max(recent,default=0)>=target*1.2))
    if phase=='shop':
        shop=v['shop']['jokers']; weights=dict(baseline['weights'])
        for k in core: weights[k]=max(weights.get(k,5),34)
        weights.update(j_square=38,j_trousers=58,j_supernova=50,j_gros_michel=36,j_cavendish=80,j_even_steven=28,j_blue_joker=29,j_mad=34,j_scary_face=20)
        for k in mult: weights[k]=max(weights.get(k,5),65 if ante>=4 else 42)
        # Conditional multipliers for off-plan hands have less value.
        if pair_main:
            for k in ('j_tribe','j_order','j_trio'):weights[k]=18
        for k in econ: weights[k]=52 if secure and len(keys&econ)<1 else 4
        # Actively buy the main planet ahead of marginal upgrades, especially when still level 1.
        for a in legal:
            if isinstance(a,A.BuyAndUse) and pair_main and shop[a.shop_index]['key']=='c_uranus' and cash>=shop[a.shop_index]['cost'] and (not secure or cash-shop[a.shop_index]['cost']>=min(10,max(0,cash-3)) or v['hands']['Two Pair']['level']==1):
                return a,'[主力升級] 買天王星，集中培養兩對',[]
        # If safe, protect principal. Cheap economy cards may be bought as investment.
        if secure and len(keys&econ)<1:
            for a in legal:
                if isinstance(a,A.BuyCard) and shop[a.shop_index]['key'] in econ and cash>=shop[a.shop_index]['cost'] and (cash<=25 or cash-shop[a.shop_index]['cost']>=25):
                    return a,'[現金流] 購買可配合的經濟小丑 '+shop[a.shop_index]['key'],[]
        reserve=min(25,cash) if secure else 0
        # A paid reroll is emergency-only; don't burn all cash without purchase capacity.
        rerolls=1 if not secure and cash>=10 else 0
        q={**baseline,'weights':weights,'reserve':reserve,'rerolls':rerolls,'buy_threshold':20 if secure else 10,'replace_margin':10,'planets':['c_uranus'] if pair_main else baseline['planets']}
        a,r,t=original(g,q,used,A,Illegal)
        return a,f'[商店] 生存餘裕={secure}；Boss 每手需求 {target:.0f}；主力兩對={pair_main}；{r}',t
    if phase=='selecting_hand' and not any(c.get('face_down') for c in v['hand']+held):
        n=len(v['hand']); remaining=blind['chips']-game['chips']; hands=cr['hands_left']; needed=remaining/max(1,hands)
        shadow=type(g).from_player_view(v,seed='COACH1'); opts=[]
        for k in range(1,min(n,5)+1):
            for ix in itertools.combinations(range(n),k):
                try:
                    if g.check(A.PlayHand(ix)) is not None:continue
                    s=shadow.preview_play(ix,rolls='low')
                except Illegal:continue
                if s.total<=0:continue
                todo=sum(1 for c in held if c.get('key')=='j_todo_list' and not c.get('debuff') and c['ability'].get('to_do_poker_hand')==s.hand_type)
                growth=int('j_square' in keys and k==4)+int('j_trousers' in keys and s.hand_type in ('Two Pair','Full House'))
                opts.append((s.total,ix,s.hand_type,todo,growth))
        opts.sort(reverse=True)
        wins=[x for x in opts if x[0]>=remaining]
        top=[{'indices':list(x[1]),'low_score':x[0],'hand':x[2],'todo':x[3],'growth':x[4]} for x in opts[:3]]
        if wins:
            # Safe spare hand: preserve visible disjoint winning cards; no training on boss.
            if hands>=2 and not blind.get('boss'):
                spare=[x for x in opts if x[0]<remaining and (x[3] or x[4]) and any(w[0]>=remaining*1.25 and not set(w[1])&set(x[1]) for w in wins)]
                if spare:
                    s,ix,h,e,b=max(spare,key=lambda x:(x[3],x[4],x[0]));return A.PlayHand(ix),f'[安全額外手] {h}；待辦={e}；養成={b}；估分 {s}；保留不重疊的高分牌',top
            # If options already win, favor direct payout or growth; no score sacrifice required.
            s,ix,h,e,b=max(wins,key=lambda x:(x[3],x[4],int(pair_main and x[2]=='Two Pair'),x[0]))
            return A.PlayHand(ix),f'[直接過關] {h}；待辦={e}；養成={b}；估分 {s}',top
        if opts:
            best=opts[0][0]
            # Keep near-maximum damage while deliberately triggering compatible income or growth.
            useful=[x for x in opts if x[0]>=max(needed,best*.93) and (x[3] or (pair_main and x[2]=='Two Pair') or x[4])]
            if useful and hands>=2:
                s,ix,h,e,b=max(useful,key=lambda x:(x[3],int(pair_main and x[2]=='Two Pair'),x[4],x[0]));return A.PlayHand(ix),f'[配合小丑] {h}；待辦={e}；養成={b}；估分 {s}，每手需求 {needed:.0f}',top
    a,r,t=original(g,baseline,used,A,Illegal)
    return a,'[生存] '+r,t
coach.choose=choose
if __name__=='__main__':sys.exit(coach.main())
