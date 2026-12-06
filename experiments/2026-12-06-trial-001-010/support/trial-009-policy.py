"""Trial 009: exact baseline through first boss, then adaptive Revenger interpretation.
Only player-visible state; no actual seed or future draws consulted by policy.
"""
import sys,pathlib,statistics,itertools
root=pathlib.Path('/mnt/data/full-coach-16274785')
sys.path.insert(0,str(root/'full'))
import coach
original=coach.choose
baseline=coach.load_report(root/'private/full-runs/trial-001')['policy']
guide=coach.policy_merge(baseline,coach.read('/mnt/data/trial-002-patch.json'))
econ={'j_golden','j_cloud_9','j_rocket','j_to_the_moon','j_mail','j_todo_list','j_delayed_grat','j_reserved_parking','j_egg','j_business','j_faceless','j_satellite','j_ticket'}
core={'j_square','j_trousers','j_supernova','j_green_joker','j_ride_the_bus','j_runner','j_castle','j_bull','j_bootstraps','j_flash','j_hologram','j_constellation'}
mult={'j_cavendish','j_blueprint','j_brainstorm','j_card_sharp','j_blackboard','j_duo','j_tribe','j_order','j_trio','j_constellation','j_hologram','j_campfire','j_stencil','j_vampire'}
planet={'Pair':'c_mercury','Two Pair':'c_uranus','Three of a Kind':'c_venus','Straight':'c_saturn','Flush':'c_jupiter','Full House':'c_earth','Four of a Kind':'c_mars','High Card':'c_pluto','Straight Flush':'c_neptune'}
def choose(g,p,used,A,Illegal):
    v=coach.public_state(g); game=v['game']; ante=game['ante']; phase=v['phase']; held=v['jokers']; keys={c.get('key') for c in held}; cash=game['dollars']; blind=v.get('blind') or {}; boss=v['blinds']['Boss']; legal=g.legal_actions()
    hist=used.setdefault('observed_scores',[]); count=game['hands_played']; last=v.get('last_score')
    if last and count!=used.get('last_count'):
        hist.append((last['total'],last['hand_type']));used['last_count']=count
    if ante==1 or (ante==2 and phase=='round_eval' and game['round']==3):
        a,r,t=original(g,baseline,used,A,Illegal);return a,'[首 Boss 基準] '+r,t
    recent=[s for s,h in hist[-8:] if s>0]; typical=statistics.median(recent) if recent else 0
    boss_hands=1 if boss['key']=='bl_needle' else 4
    target=boss['chips']/boss_hands
    # Need margin before economizing, especially after losses or a one-hand boss.
    secure=len(keys-econ)>=2 and typical>=target*1.25
    phase_label='經濟/養成' if secure else '過渡/補火力'
    pref=game['most_played_hand'];
    if 'j_trousers' in keys: pref='Two Pair'
    elif 'j_card_sharp' in keys or 'j_supernova' in keys: pref=game['most_played_hand']
    elif recent:
        # prefer established hand only once repeated and scoring well
        options=[(statistics.median([s for s,h in hist[-12:] if h==name]),name) for name in planet if sum(h==name for s,h in hist[-12:])>=2]
        if options: pref=max(options)[1]
    if phase=='shop':
        shop=v['shop']['jokers']; weights=dict(guide['weights']);
        # Economy cards are desirable only once existing scoring is adequate.
        for k in econ: weights[k]=60 if secure and len(keys&econ)<2 else 6
        # Early transitional scoring matters; later favor scaling and Xmult.
        if not secure:
            for k,w in baseline['weights'].items(): weights[k]=max(weights.get(k,5),w+15)
        if ante>=4:
            for k in mult: weights[k]=min(100,weights.get(k,40)+18)
        # Ensure investments match currently useful hand types when possible.
        for name,k in [('Pair','j_jolly'),('Two Pair','j_mad'),('Straight','j_crazy'),('Flush','j_droll'),('Three of a Kind','j_zany')]:
            if name!=pref: weights[k]=min(weights.get(k,12),16)
        # Prioritize cash flow, but allow necessary scoring purchases; no paid speculation while building savings.
        reserve=min(25,max(0,cash-5)) if secure else 0
        q={**baseline,'weights':weights,'reserve':reserve,'rerolls':0 if secure and cash<30 else 1,'buy_threshold':16 if secure else 10,'replace_margin':12,'planets':[planet.get(pref,'c_uranus')] if secure else list(dict.fromkeys(baseline['planets']+[planet.get(pref,'c_uranus')]))}
        # Economy purchases may dip below target if they are cheap and leave scoring slots intact.
        for a in legal:
            if isinstance(a,A.BuyCard) and shop[a.shop_index]['key'] in econ and secure and len(keys&econ)<2 and cash-shop[a.shop_index]['cost']>=0 and (cash>=10 or game['round']<=6):
                return a,f'[{phase_label}] 購買經濟小丑 {shop[a.shop_index]["key"]}，建立現金流',[]
        a,r,t=original(g,q,used,A,Illegal)
        return a,f'[{phase_label}] 近期每手中位 {typical:.0f}；Boss 每手需求 {target:.0f}；主力 {pref}；{r}',t
    if phase=='selecting_hand' and secure and not blind.get('boss') and not any(c.get('face_down') for c in v['hand']+held) and ('j_square' in keys or 'j_trousers' in keys) and v['current_round']['hands_left']>=3:
        # Only grow when a visible winning hand can be left intact in the current hand.
        n=len(v['hand']); remaining=blind['chips']-game['chips']; shadow=type(g).from_player_view(v,seed='COACH1'); opts=[]
        for k in range(1,min(5,n)+1):
            for ix in itertools.combinations(range(n),k):
                try:
                    if g.check(A.PlayHand(ix)) is not None: continue
                    s=shadow.preview_play(ix,rolls='low')
                except Illegal: continue
                opts.append((s.total,ix,s.hand_type))
        wins=[x for x in opts if x[0]>=remaining*1.2]
        growth=[x for x in opts if 0<x[0]<remaining and (('j_square' in keys and len(x[1])==4) or ('j_trousers' in keys and x[2] in ('Two Pair','Full House'))) and any(not set(x[1])&set(w[1]) for w in wins)]
        if growth:
            s,ix,h=max(growth);return A.PlayHand(ix),f'[核心養成] 保留不重疊的過關牌組，先出 {h} 培養小丑；估分 {s}',[]
    a,r,t=original(g,baseline,used,A,Illegal)
    return a,f'[{phase_label}] {r}',t
coach.choose=choose
if __name__=='__main__':sys.exit(coach.main())
