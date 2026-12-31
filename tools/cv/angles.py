# Angles par piste pour le CV cible de Gonzi.
# Regle : on reformule et on reordonne des faits deja dans le CV, on n'ajoute aucun fait.
# Usage : over = angles.over('st'|'risk'|'am'|'ma'|'ops', 'fr'|'en', poste, ent, mois)
#   FR : mk.build(out, poste, ent, mois, la1, la2, over)
#   EN : build_cv.build(base_en, out, 'en', over.pop('profil'), [L[la1], L[la2]], 0, over)
# Puces L&A par piste : LA[piste]

LA = {'st': ('C', 'D'), 'risk': ('C', 'D'), 'am': ('A', 'D'), 'ma': ('B', 'C'), 'ops': ('C', 'B')}

FR = {
 'p1': "Étudiant en Master Finance (ESSCA Grande École), je cherche un stage de 6 mois en {poste} chez {ent} à partir de {mois}.",
 'p2': {
  'st':   "Deux systèmes de trading automatisés construits à l'aide d'outils d'IA, dont un exploité en réel (flux d'ordres, exécution, suivi du P&L).",
  'risk': "Stratégie de crise backtestée sur 10 ans avec contraintes d'exécution réalistes (information ratio de 0,91 face au SPY) et écart papier/réel mesuré en conditions réelles, à l'aide d'outils d'IA.",
  'am':   "Propositions d'allocation et points de marché hebdomadaires pour les conseillers de L&A Finance ; deux stratégies quantitatives construites à l'aide d'outils d'IA.",
  'ma':   "Notes d'analyse et dossiers d'audit client chez L&A Finance ; stratégie d'investissement backtestée sur 10 ans à l'aide d'outils d'IA.",
  'ops':  "Traitement et contrôle de transactions clients avec le Middle et le Back Office chez L&A Finance ; deux systèmes de trading automatisés construits à l'aide d'outils d'IA.",
 },
 'p3': {
  'st':   "Actuellement Assistant Conseiller en Gestion de Patrimoine chez L&A Finance ; revendeur indépendant de 2018 à 2025 (marge nette ~50 %).",
  'risk': "Actuellement Assistant Conseiller en Gestion de Patrimoine chez L&A Finance (contrôle des transactions clients).",
  'am':   "Actuellement Assistant Conseiller en Gestion de Patrimoine chez L&A Finance ; revendeur indépendant de 2018 à 2025 (marge nette ~50 %).",
  'ma':   "Actuellement Assistant Conseiller en Gestion de Patrimoine ; revendeur indépendant rentable de 2018 à 2025 (marge nette ~50 %).",
  'ops':  "Actuellement Assistant Conseiller en Gestion de Patrimoine ; sens du détail acquis sur des ventes de 50 000 € à 500 000 € chez Mecanicus.",
 },
 'm1c': {
  'st':   "Pricing des dérivés (Black-Scholes), modélisation des taux, calcul stochastique, ingénierie financière, gestion quantitative des risques, gestion de portefeuille, méthodes empiriques en finance et normes IFRS",
  'risk': "Gestion quantitative des risques, calcul stochastique, méthodes empiriques en finance, pricing des dérivés (Black-Scholes), modélisation des taux, ingénierie financière, gestion de portefeuille et normes IFRS",
  'am':   "Gestion de portefeuille, gestion quantitative des risques, méthodes empiriques en finance, modélisation des taux, pricing des dérivés (Black-Scholes), calcul stochastique, ingénierie financière et normes IFRS",
  'ma':   "Normes IFRS, ingénierie financière, gestion de portefeuille, modélisation des taux, gestion quantitative des risques, méthodes empiriques en finance, pricing des dérivés (Black-Scholes) et calcul stochastique",
  'ops':  "Pricing des dérivés (Black-Scholes), gestion quantitative des risques, normes IFRS, modélisation des taux, ingénierie financière, gestion de portefeuille, calcul stochastique et méthodes empiriques en finance",
 },
 'mscc': {
  'st':   "Marchés financiers et modélisation, gestion des risques, machine learning, data science, programmation Python, fintech, investissement ESG, M&A, private equity et banque d'investissement",
  'risk': "Gestion des risques, marchés financiers et modélisation, machine learning, data science, programmation Python, fintech, investissement ESG, M&A, private equity et banque d'investissement",
  'am':   "Marchés financiers et modélisation, investissement ESG, gestion des risques, data science, machine learning, programmation Python, fintech, M&A, private equity et banque d'investissement",
  'ma':   "M&A, private equity et banque d'investissement, marchés financiers et modélisation, gestion des risques, investissement ESG, data science, machine learning, programmation Python et fintech",
  'ops':  "Marchés financiers et modélisation, gestion des risques, fintech, data science, machine learning, programmation Python, investissement ESG, M&A, private equity et banque d'investissement",
 },
 'mec': {
  'st':   ("Contribution à plus de 10 ventes à forte valeur, entre 50 000 € et 500 000 €, grâce à une relation client soignée et au souci du détail",
           "Gestion d'un stock de voitures de luxe de plus de 3 000 000 € et de la logistique associée"),
  'risk': ("Gestion d'un stock de voitures de luxe de plus de 3 000 000 € et de la logistique associée",
           "Contribution à plus de 10 ventes à forte valeur, entre 50 000 € et 500 000 €, avec rigueur et souci du détail sur chaque dossier"),
  'am':   ("Contribution à plus de 10 ventes à forte valeur, entre 50 000 € et 500 000 €, grâce à une relation client soignée et au souci du détail",
           "Gestion d'un stock de voitures de luxe de plus de 3 000 000 € et de la logistique associée"),
  'ma':   ("Contribution à plus de 10 ventes à forte valeur, entre 50 000 € et 500 000 €, avec rigueur et souci du détail sur chaque dossier",
           "Gestion d'un stock de voitures de luxe de plus de 3 000 000 € et de la logistique associée"),
  'ops':  ("Gestion d'un stock de voitures de luxe de plus de 3 000 000 € et de la logistique associée",
           "Contribution à plus de 10 ventes à forte valeur, entre 50 000 € et 500 000 €, avec rigueur et souci du détail sur chaque dossier"),
 },
 'rs': {
  'st':   ("Identification d'opportunités de marché et optimisation des prix de revente : plus de 10 000 € de chiffre d'affaires et 5 000 € de bénéfice",
           "Achat et revente de produits et de vêtements de luxe et en édition limitée"),
  'risk': ("Achat et revente de produits et de vêtements de luxe et en édition limitée",
           "Plus de 10 000 € de chiffre d'affaires et 5 000 € de bénéfice grâce à l'identification d'opportunités de marché et à l'optimisation des prix de revente"),
  'am':   ("Achat et revente de produits et de vêtements de luxe et en édition limitée",
           "Plus de 10 000 € de chiffre d'affaires et 5 000 € de bénéfice grâce à l'identification d'opportunités de marché et à l'optimisation des prix de revente"),
  'ma':   ("Activité rentable menée pendant 7 ans : plus de 10 000 € de chiffre d'affaires et 5 000 € de bénéfice (marge nette ~50 %)",
           "Achat et revente de produits de luxe et en édition limitée, avec identification des opportunités et optimisation des prix de revente"),
  'ops':  ("Achat et revente de produits et de vêtements de luxe et en édition limitée",
           "Plus de 10 000 € de chiffre d'affaires et 5 000 € de bénéfice grâce à l'identification d'opportunités de marché et à l'optimisation des prix de revente"),
 },
 'sk2': {
  'st': "Bloomberg Terminal, Refinitiv Workspace, Microsoft Office (Excel avancé)",
  'risk': "Bloomberg Terminal, Refinitiv Workspace, Microsoft Office (Excel avancé)",
  'am': "Bloomberg Terminal, Microsoft Office (Excel avancé), Refinitiv Workspace",
  'ma': "Microsoft Office (Excel avancé), Bloomberg Terminal, Refinitiv Workspace",
  'ops': "Microsoft Office (Excel avancé), Bloomberg Terminal, Refinitiv Workspace",
 },
}

EN = {
 'p1': "Master in Finance student (ESSCA Grande École) seeking a six month internship as {poste} at {ent} starting {mois}.",
 'p2': {
  'st':   "Built two automated trading systems with AI tools, one run live (order flow, execution, live P&L tracking).",
  'risk': "Crisis strategy backtested over 10 years with realistic execution constraints (0.91 information ratio vs SPY) and a measured paper vs live gap, built with AI tools.",
  'am':   "Asset allocation proposals and weekly market updates for L&A Finance advisors; two quantitative strategies built with AI tools.",
  'ma':   "Analysis notes and client audit files at L&A Finance; investment strategy backtested over 10 years with AI tools.",
  'ops':  "Processing and control of client transactions with Middle and Back Office at L&A Finance; two automated trading systems built with AI tools.",
 },
 'p3': {
  'st':   "Currently Wealth Management Assistant at L&A Finance; independent reseller from 2018 to 2025 (~50% net margin).",
  'risk': "Currently Wealth Management Assistant at L&A Finance (client transaction control).",
  'am':   "Currently Wealth Management Assistant at L&A Finance; independent reseller from 2018 to 2025 (~50% net margin).",
  'ma':   "Currently Wealth Management Assistant; profitable independent reseller from 2018 to 2025 (~50% net margin).",
  'ops':  "Currently Wealth Management Assistant; attention to detail built on €50,000 to €500,000 sales at Mecanicus.",
 },
 'm1c': {
  'st':   "Derivative Pricing (Black Scholes), Fixed Income Modeling, Stochastic Calculus, Financial Engineering, Quantitative Risk Management, Portfolio Management, Empirical methods in Finance and IFRS Standards",
  'risk': "Quantitative Risk Management, Stochastic Calculus, Empirical methods in Finance, Derivative Pricing (Black Scholes), Fixed Income Modeling, Financial Engineering, Portfolio Management and IFRS Standards",
  'am':   "Portfolio Management, Quantitative Risk Management, Empirical methods in Finance, Fixed Income Modeling, Derivative Pricing (Black Scholes), Stochastic Calculus, Financial Engineering and IFRS Standards",
  'ma':   "IFRS Standards, Financial Engineering, Portfolio Management, Fixed Income Modeling, Quantitative Risk Management, Empirical methods in Finance, Derivative Pricing (Black Scholes) and Stochastic Calculus",
  'ops':  "Derivative Pricing (Black Scholes), Quantitative Risk Management, IFRS Standards, Fixed Income Modeling, Financial Engineering, Portfolio Management, Stochastic Calculus and Empirical methods in Finance",
 },
 'mscc': {
  'st':   "Financial Markets and Modeling, Risk Management, Machine Learning, Data Science, Python Programming, Fintech, ESG Investments, Merger & Acquisition, Private Equity and Investment Banking",
  'risk': "Risk Management, Financial Markets and Modeling, Machine Learning, Data Science, Python Programming, Fintech, ESG Investments, Merger & Acquisition, Private Equity and Investment Banking",
  'am':   "Financial Markets and Modeling, ESG Investments, Risk Management, Data Science, Machine Learning, Python Programming, Fintech, Merger & Acquisition, Private Equity and Investment Banking",
  'ma':   "Merger & Acquisition, Private Equity and Investment Banking, Financial Markets and Modeling, Risk Management, ESG Investments, Data Science, Machine Learning, Python Programming and Fintech",
  'ops':  "Financial Markets and Modeling, Risk Management, Fintech, Data Science, Machine Learning, Python Programming, ESG Investments, Merger & Acquisition, Private Equity and Investment Banking",
 },
 'mec': {
  'st':   ("Contributed to 10+ high value sales between €50,000 and €500,000 through strong client relationships and attention to detail",
           "Managed luxury car inventory worth over €3,000,000 and related logistics"),
  'risk': ("Managed luxury car inventory worth over €3,000,000 and related logistics",
           "Contributed to 10+ high value sales between €50,000 and €500,000 with rigour and attention to detail on every file"),
  'am':   ("Contributed to 10+ high value sales between €50,000 and €500,000 through strong client relationships and attention to detail",
           "Managed luxury car inventory worth over €3,000,000 and related logistics"),
  'ma':   ("Contributed to 10+ high value sales between €50,000 and €500,000 with rigour and attention to detail on every file",
           "Managed luxury car inventory worth over €3,000,000 and related logistics"),
  'ops':  ("Managed luxury car inventory worth over €3,000,000 and related logistics",
           "Contributed to 10+ high value sales between €50,000 and €500,000 with rigour and attention to detail on every file"),
 },
 'rs': {
  'st':   ("Identified market opportunities and optimized resale pricing, generating €10,000+ in revenues and €5,000 in profit",
           "Purchased and sold luxury and limited edition products and clothing"),
  'risk': ("Purchased and sold luxury and limited edition products and clothing",
           "Generated €10,000+ in revenues and €5,000 in profit by identifying market opportunities and optimizing resale pricing"),
  'am':   ("Purchased and sold luxury and limited edition products and clothing",
           "Generated €10,000+ in revenues and €5,000 in profit by identifying market opportunities and optimizing resale pricing"),
  'ma':   ("Ran a profitable business for 7 years: €10,000+ in revenues and €5,000 in profit (~50% net margin)",
           "Purchased and sold luxury and limited edition goods, identifying opportunities and optimizing resale pricing"),
  'ops':  ("Purchased and sold luxury and limited edition products and clothing",
           "Generated €10,000+ in revenues and €5,000 in profit by identifying market opportunities and optimizing resale pricing"),
 },
 'sk2': {
  'st': ": Bloomberg Terminal, Refinitiv Workspace, Microsoft Office (advanced Excel)",
  'risk': ": Bloomberg Terminal, Refinitiv Workspace, Microsoft Office (advanced Excel)",
  'am': ": Bloomberg Terminal, Microsoft Office (advanced Excel), Refinitiv Workspace",
  'ma': ": Microsoft Office (advanced Excel), Bloomberg Terminal, Refinitiv Workspace",
  'ops': ": Microsoft Office (advanced Excel), Bloomberg Terminal, Refinitiv Workspace",
 },
}


def over(piste, lang, poste, ent, mois):
    D = FR if lang == 'fr' else EN
    # Profil minimaliste (choix de Gonzi du 31/12/2026) : une seule phrase, sans p2/p3.
    PROF = {'fr': "Étudiant en Master Finance (ESSCA), en césure : stage de 6 mois en {poste} chez {ent} à partir de {mois}.",
            'en': "Master in Finance student (ESSCA) on a gap year, seeking a six month {poste} internship at {ent} from {mois}."}
    o = {'profil': PROF[lang].format(poste=poste, ent=ent, mois=mois),
         'm1c': D['m1c'][piste], 'mscc': D['mscc'][piste],
         'mec1': D['mec'][piste][0], 'mec2': D['mec'][piste][1],
         'rs1': D['rs'][piste][0], 'rs2': D['rs'][piste][1]}
    if lang == 'fr':
        o['sk2'] = D['sk2'][piste]
    else:
        import sys; sys.path.insert(0, '/home/claude/cv_scripts'); import build_cv as b
        sk = [list(x) for x in b.TXT['en']['sk']]; sk[1][1] = D['sk2'][piste]; o['sk'] = sk
    return o
