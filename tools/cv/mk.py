from fontfix import force_font, set_la_end
import docx, sys, json, re
base='/home/claude/cv_out/base_norm.docx'
A="Construction de propositions d'allocation pour les clients en assurance vie et PER (choix des supports, profil de risque, frais) et préparation des présentations de stratégie patrimoniale utilisées par les conseillers"
B="Rédaction des notes d'analyse patrimoniale et des dossiers d'audit client à partir des rendez-vous enregistrés, et préparation des fiches conseiller avant les rendez-vous prospects, à l'aide de workflows IA"
C="Traitement et contrôle de transactions clients sur différents produits d'investissement (assurance vie, SCPI, comptes titres), en coordination avec le Middle et le Back Office pour les contrôles de conformité post-marché"
D="Suivi des marchés et rédaction de points de marché hebdomadaires et de notes techniques utilisés par les conseillers en rendez-vous clients"
BUL={'A':A,'B':B,'C':C,'D':D}
def setruns(p,texts):
    for i,r in enumerate(p.runs):
        r.text = texts[i] if i<len(texts) and texts[i] is not None else (r.text if i<len(texts) else '')
def one(p,t):
    for i,r in enumerate(p.runs): r.text = t if i==0 else ''
DEF={'m1c': 'Méthodes empiriques en finance, calcul stochastique, pricing des dérivés (Black-Scholes), modélisation des taux, normes IFRS, gestion quantitative des risques, ingénierie financière et gestion de portefeuille', 'mscc': "Programmation Python, data science, machine learning, marchés financiers et modélisation, gestion des risques, investissement ESG, fintech, M&A, private equity et banque d'investissement", 'mec1': 'Contribution à plus de 10 ventes à forte valeur, entre 50 000 € et 500 000 €, grâce à une relation client soignée et au souci du détail', 'mec2': "Gestion d'un stock de voitures de luxe de plus de 3 000 000 € et de la logistique associée", 'rs1': 'Achat et revente de produits et de vêtements de luxe et en édition limitée', 'rs2': "Plus de 10 000 € de chiffre d'affaires et 5 000 € de bénéfice grâce à l'identification d'opportunités de marché et à l'optimisation des prix de revente", 'c0': "Système automatisé conçu à l'aide d'outils d'IA pour tirer parti des crises de marché et des mauvaises valorisations dues à la panique lors des phases de récession", 'c1': "Contraintes d'exécution réalistes : coûts de transaction (15 pb), limites de liquidité (20 % de l'ADV) et taille des positions selon des indicateurs de gravité de crise", 'c2': 'Backtest sur 10 ans (2016-2026) incluant le krach COVID-19 : information ratio de 0,91 face au SPY grâce au retour à la moyenne', 'c3': "Architecture à deux courtiers avec détection de crise en temps réel, déclencheurs d'entrée et de sortie automatisés et suivi des risques via une base SQLite", 'p1': "Réalisé en TypeScript/Node.js à l'aide d'outils d'IA : agrégation des flux d'ordres de 8 bourses (Binance, Coinbase, Kraken, OKX…) en un signal directionnel", 'p2': "Carnet d'ordres L2 en temps réel, ordres signés et règlement on-chain ; déploiement AWS avec tableau de bord P&L en direct", 'p3': "Test de dizaines de variantes de stratégie (flux d'ordres, couverture, scalping, filtre d'actualités par LLM) et rapprochement quotidien du P&L avec les soldes on-chain", 'p4': 'Écart papier/réel mesuré (+208 $/jour contre −130 $/jour) dû au slippage et aux frais ; aucun avantage net durable, stratégie arrêtée', 'p0': "Système de trading automatisé exploité en réel sur des marchés binaires BTC court terme, à partir des flux d'ordres multi-bourses en temps réel", 'sk1': ' Claude Code en Python (pandas, NumPy), TypeScript/Node.js, SQL, VBA', 'sk2': 'Bloomberg Terminal, Refinitiv Workspace, Microsoft Office (Excel avancé)', 'sk3': ' Git, API REST/WebSocket, AWS, intégration de LLM, développement assisté par IA (Claude Code)'}
def build(out,poste,ent,mois,b1,b2,over=None):
    T=dict(DEF); T.update(over or {})
    d=docx.Document(base); P=d.paragraphs
    one(P[3],'Profil') if False else setruns(P[3],['Profil',''])
    one(P[4],T['profil'] if 'profil' in T else f"Étudiant en Master Finance (ESSCA Grande École), cherche un stage de 6 mois (poste : {poste}) chez {ent} à partir de {mois}. Deux systèmes de trading automatisés construits à l'aide d'outils d'IA (signaux, exécution, suivi du P&L en temps réel). Actuellement Assistant Conseiller en Gestion de Patrimoine chez L&A Finance ; revendeur indépendant de 2018 à 2025 (marge nette ~50 %).")
    setruns(P[6],['Formation',''])
    pass  # P8 constant in base
    setruns(P[9],['Master 1 en Finance, Comptabilité et Contrôle de gestion\t','Sept 2025 - Mai 2026'])
    one(P[10],T['m1c'])
    setruns(P[12],['Admis en MSc Finance & Data Analytics\t',T.get('mscd','Sept 2027 - Juil 2028 (prévu)')])
    one(P[13],T['mscc'])
    setruns(P[15],['Ritsumeikan Asia Pacific University\tBeppu, Japon'])
    setruns(P[16],["Semestre d'échange universitaire\t",'Avr 2025 - Juil 2025',''])
    setruns(P[18],['Collège/Lycée Institut Notre-Dame','\t','Saint-Germain-en-Laye, France'])
    setruns(P[19],['Baccalauréat général, spécialités Mathématiques et Sciences économiques - ','GPA : 4.0','\t','Sept 2019 - Juil 2022'])
    setruns(P[23],['TOEIC ','- 975/990\t','Déc 2025'])
    setruns(P[24],['Autorité des marchés financiers',' (AMF)\t','Prévue déc 2026'])
    setruns(P[26],['Expérience professionnelle',''])
    setruns(P[29],['Assistant Conseiller en Gestion de Patrimoine\t','Sept 2026 - Fév 2027'])
    one(P[31],T.get('la1',BUL.get(b1,b1))); one(P[32],T.get('la2',BUL.get(b2,b2)))
    setruns(P[35],['Stagiaire Assistant Commercial\t','Mai 2024 - Juil 2024'])
    one(P[37],T['mec1'])
    one(P[38],T['mec2'])
    setruns(P[40],["Revendeur indépendant d'articles de luxe et d'éditions limitées ",'\t','Paris, France'])
    setruns(P[41],['Auto-entrepreneur\t','Jan 2018 - Sept 2025',''])
    one(P[42],T['rs1'])
    one(P[43],T['rs2'])
    setruns(P[45],['Projets de recherche',''])
    setruns(P[47],['Stratégie de trading algorithmique en période de crise','\t','Jan 2026 - Juin 2026',''])
    one(P[48],T['c0'])
    one(P[49],T['c1'])
    one(P[50],T['c2'])
    one(P[51],T['c3'])
    setruns(P[53],['Système de trading BTC court terme sur Polymarket','\t','Mars 2026 - Juil 2026','',''])
    setruns(P[54],[T['p0'],'',''])
    one(P[55],T['p1'])
    one(P[56],T['p2'])
    one(P[57],T['p3'])
    one(P[58],T['p4'])
    setruns(P[60],['Compétences',''])
    setruns(P[62],['Programmation',' :',T['sk1']])
    setruns(P[63],['Outils financiers : ',T['sk2']])
    setruns(P[64],['Autres :',T['sk3']])
    setruns(P[65],['Langues : ','Anglais (courant, C1)',',',' ','Français (natif), Espagnol',' (','B2',')',''])
    setruns(P[66],["Centres d'intérêt",' : ','Voyage, Ski, Football, Sudoku'])
    import copy
    src=P[57].runs[0]._r.rPr
    for r in P[58].runs:
        if src is not None:
            old=r._r.rPr
            if old is not None: r._r.remove(old)
            r._r.insert(0,copy.deepcopy(src))
    set_la_end(d, T.get('profil',''), 'fr')
    force_font(d)
    d.save(out)
if __name__=='__main__':
    a=sys.argv; build(a[1],a[2],a[3],a[4],a[5],a[6])
