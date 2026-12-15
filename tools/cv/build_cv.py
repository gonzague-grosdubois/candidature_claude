import sys, copy, re, json
import docx
from docx.shared import Emu
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml.ns import qn

TXT = {
'en': dict(
 H=dict(p='Profile',e='Education',c='Certifications',x='Professional Experience',r='Research Projects',s='Summary of skills'),
 m1='Master 1 in Financial, Accounting and Management Control', m1d='Sept 2025 - May 2026',
 m1c="Empirical methods in Finance, Stochastic Calculus, Derivative Pricing (Black Scholes), Fixed Income Modeling, IFRS Standards, Quantitative Risk Management, Financial Engineering and Portfolio Management",
 msc='Accepted for an MSc in Finance & Data Analytics', mscd='Sept 2027 - Jul 2028 (Expected)',
 mscc="Python Programming, Data Science, Machine Learning, Financial Markets and Modeling, Risk Management, ESG Investments, Fintech, Merger & Acquisition, Private Equity and Investment Banking",
 apu='Semester Exchange Program', apud='Apr 2025 - Jul 2025', japan='Beppu, Japan',
 bac='General Baccalaureate specialized in Mathematics and Economics - ', bacd='Sept 2019 - Jul 2022',
 bmc='Jan 2026', toeic='Dec 2025', amf='Expected Dec 2026',
 la='Wealth Management Assistant', lad='Sept 2026 - Feb 2027',
 mec='Sales Assistant Intern', mecd='May 2024 - Jul 2024',
 mec1=[('Contributed to 10+ high-value sales between ',0),('€',1),('50,000 and ',0),('€',1),('500,000 through strong client relationships and attention to detail',0)],
 mec2=[('Managed luxury car inventory worth over ',0),('€',1),('3,000,000 and related logistics',0)],
 rs='Independent Reseller Luxury & Limited-Edition Goods', rsj='Self-employed', rsd='Jan 2018 - Sept 2025',
 rs1='Purchased and sold luxury and limited-edition products and clothing',
 rs2='Generated €10,000+ in revenues and €5,000 in profit by identifying market opportunities and optimizing resale pricing',
 c_t='Crisis Driven Algorithmic Trading Strategy', c_d='Jan 2026 - Jun 2026',
 c0='Developed an automated system to capitalize on market crises and panic-driven mispricings during economic downturns',
 c1='Implemented realistic execution constraints: transaction costs (15 bps), liquidity limits (20% ADV), and position sizing based on crisis severity indicators',
 c2='Backtested over 10 years (2016-2026) capturing major crashes including COVID-19, achieving a 0.91 information ratio vs SPY by exploiting mean-reversion during panic sell-offs',
 c3='Deployed dual-broker architecture with real-time crisis detection, automated entry/exit triggers, and risk monitoring via SQLite database',
 p_t='Polymarket BTC Short-Term Trading System', p_d='Mar 2026 - Jul 2026',
 p0='Automated trading system run live on short-term BTC binary markets, built with AI tools (TypeScript/Node.js)',
 p1='Aggregated real-time order flow from 8 exchanges (Binance, Coinbase, Kraken, OKX…) into a directional trading signal',
 p2='Maintained a real-time L2 order book and executed signed orders with live fill tracking and on-chain settlement; deployed on AWS with monitoring and a live P&L dashboard',
 p3='Tested dozens of strategy variants (order-flow, hedging, scalping, LLM-based news filter) and reconciled daily P&L against on-chain wallet snapshots',
 p4='Quantified the paper-vs-live performance gap (+$208/day paper vs −$130/day live) driven by slippage, partial fills and fees (break-even at ~82% win rate); concluded no durable net edge and shut the strategy down',
 sk=[('Programming',': Python (pandas, NumPy) via Claude Code, TypeScript/Node.js, SQL, VBA'),('Finance Tools',': Bloomberg Terminal, Refinitiv Workspace, Microsoft Office (advanced Excel)'),('Others',': Git, REST/WebSocket APIs, AWS, LLM integration, AI-assisted development (Claude Code)'),('Languages',': English (Full professional proficiency, C1), French (Native, C2), Spanish (B2)')],
 int=('Interests',': Travel, Skiing, Football (soccer), Sudoku'),
 laname='Wealth Management Assistant',
 B=dict(
  A='Built client asset allocation proposals across life insurance and retirement plans (fund mix, risk profile, fees) and prepared the client strategy presentations used by advisors',
  B='Drafted post-meeting wealth analysis notes and client audit files from recorded meetings, and prepared advisor briefings ahead of prospect meetings using AI workflows',
  C='Processed and controlled client transactions across investment products (life insurance, SCPI, securities accounts), coordinating with Middle and Back Office teams for post-trade compliance checks',
  D='Monitored markets and drafted weekly market updates and technical notes used by advisors in client meetings')),
'fr': dict(
 H=dict(p='Profil',e='Formation',c='Certifications',x='Expérience professionnelle',r='Projets de recherche',s='Compétences'),
 m1='Master 1 Finance, Comptabilité et Contrôle de gestion', m1d='Sept 2025 - Mai 2026',
 m1c="Méthodes empiriques en finance, calcul stochastique, pricing des dérivés (Black-Scholes), modélisation des taux, normes IFRS, gestion quantitative des risques, ingénierie financière et gestion de portefeuille",
 msc='Admis en MSc Finance & Data Analytics', mscd='Sept 2027 - Juil 2028 (prévu)',
 mscc="Programmation Python, data science, machine learning, marchés financiers et modélisation, gestion des risques, investissement ESG, fintech, M&A, private equity et banque d'investissement",
 apu="Semestre d’échange universitaire", apud='Avr 2025 - Juil 2025', japan='Beppu, Japon',
 bac='Baccalauréat général, spécialités Mathématiques et Économie - ', bacd='Sept 2019 - Juil 2022',
 bmc='Janv 2026', toeic='Déc 2025', amf='Prévue déc 2026',
 la='Assistant Conseiller en Gestion de Patrimoine', lad='Sept 2026 - Fév 2027',
 mec='Stagiaire Assistant Commercial', mecd='Mai 2024 - Juil 2024',
 mec1=[("Contribution à plus de 10 ventes comprises entre 50 000 € et 500 000 € grâce à une relation client solide et au souci du détail",0)],
 mec2=[("Gestion d'un parc de voitures de luxe de plus de 3 000 000 € et de la logistique associée",0)],
 rs="Revendeur indépendant, articles de luxe et éditions limitées", rsj='Auto-entrepreneur', rsd='Janv 2018 - Sept 2025',
 rs1="Achat et revente d'articles de luxe, d'éditions limitées et de vêtements",
 rs2="Plus de 10 000 € de chiffre d'affaires et 5 000 € de bénéfice en identifiant les opportunités de marché et en optimisant les prix de revente",
 c_t='Stratégie de trading algorithmique axée sur les crises', c_d='Janv 2026 - Juin 2026',
 c0='Système automatisé exploitant les anomalies de valorisation liées à la panique lors des crises de marché',
 c1="Contraintes d'exécution réalistes : coûts de transaction (15 pb), liquidité (20 % de l'ADV), taille des positions selon la gravité de la crise",
 c2="Backtest sur 10 ans (2016-2026) couvrant les grands krachs dont la COVID-19, avec un information ratio de 0,91 face au SPY en exploitant le retour à la moyenne lors des ventes de panique",
 c3="Architecture double courtier : détection des crises en temps réel, entrées/sorties automatiques, suivi des risques via SQLite",
 p_t='Système de trading court terme BTC sur Polymarket', p_d='Mars 2026 - Juil 2026',
 p0="Système de trading automatisé exploité en réel sur les marchés binaires BTC court terme, développé avec des outils d'IA (TypeScript/Node.js)",
 p1="Agrégation en temps réel du flux d'ordres de 8 plateformes (Binance, Coinbase, Kraken, OKX…) en un signal directionnel",
 p2="Carnet d'ordres L2 en temps réel, ordres signés avec suivi des exécutions et règlement on-chain ; déploiement sur AWS avec monitoring et tableau de bord P&L en direct",
 p3="Dizaines de variantes testées (order flow, couverture, scalping, filtre d'actualités par LLM), P&L rapproché chaque jour du portefeuille on-chain",
 p4="Écart papier/réel mesuré (+208 $/jour en papier contre −130 $/jour en réel) dû au slippage, aux exécutions partielles et aux frais (point mort à ~82 % de réussite) ; aucun avantage net durable, stratégie arrêtée",
 sk=[('Programmation',': Python (pandas, NumPy) via Claude Code, TypeScript/Node.js, SQL, VBA'),('Outils financiers',' : Bloomberg Terminal, Refinitiv Workspace, Microsoft Office (Excel avancé)'),('Autres',' : Git, API REST/WebSocket, AWS, intégration de LLM, développement assisté par IA (Claude Code)'),('Langues',' : Anglais (courant, C1), Français (natif), Espagnol (B2)')],
 int=("Centres d'intérêt",': Voyages, ski, football, sudoku'),
 laname='Assistant Conseiller en Gestion de Patrimoine',
 B=dict(
  A="Construction de propositions d'allocation pour les clients en assurance vie et PER (choix des supports, profil de risque, frais) et préparation des présentations de stratégie patrimoniale utilisées par les conseillers",
  B="Rédaction des notes d'analyse patrimoniale et des dossiers d'audit client à partir des rendez-vous enregistrés, et préparation des fiches conseiller avant les rendez-vous prospects, à l'aide de workflows IA",
  C="Traitement et contrôle des opérations clients sur différents supports d'investissement (assurance vie, SCPI, comptes-titres), en lien avec le Middle et le Back Office pour les contrôles de conformité post-trade",
  D="Veille de marché et rédaction de points marchés hebdomadaires et de notes techniques utilisés par les conseillers en rendez-vous client")),
}
# short versions if overflow (level 1..)
SHORT = {
'fr': dict(
 p4="Écart papier/réel mesuré (+208 $/jour contre −130 $/jour) dû au slippage et aux frais ; aucun avantage net durable, stratégie arrêtée",
 p2="Carnet d'ordres L2 en temps réel, ordres signés et règlement on-chain ; déploiement AWS avec tableau de bord P&L en direct",
 c2="Backtest sur 10 ans (2016-2026) incluant le krach COVID-19 : information ratio de 0,91 face au SPY grâce au retour à la moyenne",
 mscc="Data science, machine learning, marchés financiers et modélisation, gestion des risques, investissement ESG, M&A, private equity et banque d'investissement",
 m1c="Calcul stochastique, pricing des dérivés (Black-Scholes), modélisation des taux, gestion quantitative des risques, ingénierie financière et gestion de portefeuille"),
'en': dict(
 p4="Quantified the paper-vs-live gap (+$208/day vs −$130/day) driven by slippage and fees; concluded no durable net edge and shut the strategy down",
 p2="Maintained a real-time L2 order book with signed orders and on-chain settlement; deployed on AWS with a live P&L dashboard",
 c2="Backtested over 10 years (2016-2026) including COVID-19, achieving a 0.91 information ratio vs SPY via mean-reversion",
 mscc="Data Science, Machine Learning, Financial Markets and Modeling, Risk Management, ESG Investments, M&A, Private Equity and Investment Banking",
 m1c="Stochastic Calculus, Derivative Pricing (Black Scholes), Fixed Income Modeling, Quantitative Risk Management, Financial Engineering and Portfolio Management"),
}

def clone_run(tmpl, text, bold=None, italic=None):
    r = copy.deepcopy(tmpl)
    for ch in list(r):
        if ch.tag != qn('w:rPr'): r.remove(ch)
    rpr = r.find(qn('w:rPr'))
    if rpr is not None:
        for tag in ('w:b','w:bCs','w:i','w:iCs'):
            for e in rpr.findall(qn(tag)): rpr.remove(e)
    from docx.text.run import Run
    rr = Run(r, None)
    rr.bold = True if bold else None
    rr.italic = True if italic else None
    rr.text = text
    return r

def rebuild(p, segs, tmpl=None):
    """segs: list of (text,bold,italic) ; keeps pPr, hyperlinks untouched (not used here)"""
    runs = p._p.findall(qn('w:r'))
    t = tmpl if tmpl is not None else runs[0]
    t = copy.deepcopy(t)
    for r in runs: p._p.remove(r)
    for (text,b,i) in segs:
        p._p.append(clone_run(t, text, b, i))

def set_tab(p):
    pPr = p._p.get_or_add_pPr()
    for e in pPr.findall(qn('w:tabs')): pPr.remove(e)
    p.paragraph_format.tab_stops.add_tab_stop(Emu(6911975), WD_TAB_ALIGNMENT.RIGHT)

def lr(p, left, right, lb=True, rb=False, ri=True, tmpl=None):
    """left may be str or list of (text,bold)"""
    segs=[]
    if isinstance(left,str): segs.append((left,lb,False))
    else: segs += [(t,b,False) for t,b in left]
    segs.append(('\t',False,False))
    segs.append((right,rb,ri))
    rebuild(p, segs, tmpl)
    set_tab(p)

def bullet(p, text, tmpl=None):
    rebuild(p, [(text,False,False)], tmpl)
def bullet_segs(p, segs, tmpl=None):
    rebuild(p, [(t,bool(b),False) for t,b in segs], tmpl)

def _segs(v):
    if not isinstance(v,str): return v
    out=[]
    for i,part in enumerate(v.split('€')):
        if i: out.append(['€',1])
        if part: out.append([part,0])
    return out
def build(src, out, lang, profile, laB, short=0, over=None):
    T = dict(TXT[lang]); T.update(over or {})
    for k in ('mec1','mec2'): T[k]=_segs(T[k])
    S = SHORT[lang]
    if short>=1: T['p4']=S['p4']
    if short>=2: T['p2']=S['p2']
    if short>=3: T['c2']=S['c2']
    if short>=4: T['mscc']=S['mscc']
    if short>=5: T['m1c']=S['m1c']
    d = docx.Document(src)
    P = d.paragraphs
    # keep refs since we insert paragraphs
    P = list(P)
    def heading(p, t):
        rs = p._p.findall(qn('w:r'))
        rs[0].find(qn('w:t')).text = t
    rebuild(P[4], [(profile,False,False)])
    heading(P[3],T['H']['p']); heading(P[6],T['H']['e']); heading(P[21],T['H']['c'])
    heading(P[26],T['H']['x']); heading(P[45],T['H']['r']); heading(P[59],T['H']['s'])
    lr(P[8],'ESSCA School of Management','Paris, France',rb=True,ri=False)
    lr(P[9],T['m1'],T['m1d'],lb=False)
    bullet(P[10],T['m1c'])
    lr(P[12],T['msc'],T['mscd'],lb=False)
    bullet(P[13],T['mscc'])
    lr(P[15],'Ritsumeikan Asia Pacific University',T['japan'],rb=True,ri=False)
    lr(P[16],T['apu'],T['apud'],lb=False)
    lr(P[18],'College/Lycee Institut Notre-Dame','Saint-Germain en Laye, France',rb=True,ri=False)
    lr(P[19],[(T['bac'],0),('GPA: 4.0',1)],T['bacd'],lb=False)
    lr(P[22],'Bloomberg Market Concepts',T['bmc'])
    lr(P[23],[('TOEIC',1),(' - 975/990',0)],T['toeic'])
    lr(P[24],[('Autorité des marchés Financiers',1),(' (AMF)',0)],T['amf'])
    lr(P[28],'L&A Finance','Paris, France',rb=True,ri=False)
    lr(P[29],T['la'],T['lad'],lb=False)
    bullet(P[31],laB[0]); bullet(P[32],laB[1])
    lr(P[34],'Mecanicus','Paris, France',rb=True,ri=False)
    lr(P[35],T['mec'],T['mecd'],lb=False)
    bullet_segs(P[37],T['mec1']); bullet_segs(P[38],T['mec2'])
    lr(P[40],T['rs'],'Paris, France',rb=True,ri=False)
    lr(P[41],T['rsj'],T['rsd'],lb=False)
    bullet(P[42],T['rs1']); bullet(P[43],T['rs2'])
    # Crisis: title + split description
    tm47 = copy.deepcopy(P[47]._p.findall(qn('w:r'))[0])
    tm48 = P[48]._p.findall(qn('w:r'))[0]
    newp = copy.deepcopy(P[48]._p)
    P[47]._p.addnext(newp)
    from docx.text.paragraph import Paragraph
    NP = Paragraph(newp, P[47]._parent)
    lr(P[47],T['c_t'],T['c_d'])
    # P[47] template run was 1st run; for the new para use run template of 48
    rebuild(NP,[(T['c0'],False,False)], tm48)
    bullet(P[48],T['c1'],tm48); bullet(P[49],T['c2'],tm48); bullet(P[50],T['c3'],tm48)
    lr(P[52],T['p_t'],T['p_d'],tmpl=tm47)
    rebuild(P[53],[(T['p0'],False,False)], tm48)
    tm54 = tm48
    bullet(P[54],T['p1'],tm54); bullet(P[55],T['p2'],tm54); bullet(P[56],T['p3'],tm54); bullet(P[57],T['p4'],tm54)
    # skills
    for idx,(a,b) in zip([61,62,63,64],T['sk']):
        rebuild(P[idx],[(a,True,False),(b,False,False)], P[62]._p.findall(qn('w:r'))[0])
    rebuild(P[65],[(T['int'][0],True,False),(T['int'][1],False,False)], P[62]._p.findall(qn('w:r'))[0])
    d.save(out)

def fr_en_profile(lang, role, company, start, months, place=''):
    pass

if __name__=='__main__':
    cfg=json.load(open(sys.argv[1]))
    build(cfg['src'],cfg['out'],cfg['lang'],cfg['profile'],cfg['laB'],cfg.get('short',0),cfg.get('over'))
