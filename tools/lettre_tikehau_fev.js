const fs=require('fs');
const {Document,Packer,Paragraph,TextRun,AlignmentType}=require('docx');
const OUT='/home/claude/b2112/';
const P2FR="Je réalise actuellement un stage de six mois en tant qu'Assistant Patrimonial chez L&A Finance à Paris, cabinet de conseil en gestion de patrimoine du Groupe Rayne, où j'analyse et structure des transactions financières sur différents produits d'investissement, conduis une veille de marché quotidienne et contribue à la rédaction de supports techniques à destination des clients.";
const P2EN="I am currently completing a six month internship as Wealth Management Intern at L&A Finance in Paris, an independent wealth management advisory firm within the Groupe Rayne, where I analyse and structure financial transactions across various investment products, conduct daily market monitoring and contribute to the preparation of technical client materials.";
const FINFR="Dans l'attente de votre retour, veuillez agréer, Madame, Monsieur, l'expression de mes salutations distinguées.";
const ESSCA="Étudiant en Master 1 Finance à l'ESSCA, j'ai suivi des cours de pricing des dérivés (Black Scholes), de calcul stochastique, de modélisation des taux, d'ingénierie financière, de gestion quantitative des risques et de normes IFRS, et j'ai obtenu la certification Bloomberg Market Concepts.";
const ALGO="En m'appuyant sur des outils d'IA, j'ai conçu une stratégie algorithmique atteignant un information ratio de 0,91 par rapport au SPY sur dix ans de backtest, avec des coûts de transaction et des limites de liquidité réalistes, puis j'ai fait tourner en réel un système de trading sur huit plateformes, rapproché chaque jour le P&L et arrêté la stratégie lorsque l'écart entre résultats théoriques et réels a montré qu'elle n'avait pas d'avantage durable.";
const COMFR="Mon parcours commercial complète ce profil. Chez Mecanicus, j'ai contribué à plus de dix ventes à forte valeur, entre 50 000 et 500 000 euros, et participé à la gestion d'un stock de véhicules de luxe de plus de trois millions d'euros. Revendeur indépendant de 2018 à 2025, j'ai généré plus de 10 000 euros de chiffre d'affaires avec une marge nette d'environ 50 pour cent. Ces expériences m'ont appris la rigueur sur chaque dossier, le sens du client et la capacité à défendre un dossier avec des arguments solides. Je parle anglais couramment (TOEIC 975/990) et espagnol à un niveau B2.";
const ESSCAEN="As a Master in Finance student at ESSCA, I have studied derivative pricing, stochastic calculus, fixed income modelling, financial engineering, quantitative risk management and IFRS, and I hold the Bloomberg Market Concepts certification.";
const ALGOEN="Using AI tools, I designed a crisis driven equity strategy that achieved an information ratio of 0.91 against the SPY over a ten year backtest with realistic transaction costs and liquidity limits, and I then ran a short term BTC trading system live across eight exchanges, reconciling the P&L every day and shutting it down once the gap between paper and live results showed no lasting edge.";
const COMEN="My commercial background completes this profile. At Mecanicus, I contributed to more than ten high value sales between EUR 50,000 and EUR 500,000 and helped manage a luxury car inventory worth over EUR 3 million. As an independent reseller from 2018 to 2025, I generated more than EUR 10,000 in revenues with a net margin of around 50 percent. These experiences taught me rigour on every file, a strong client sense and the ability to defend a case with solid arguments. I am a native French speaker, fluent in English (TOEIC 975/990) and have a B2 level in Spanish.";
const L=[
{f:'LettreMotivation_Tikehau_FinancialAnalystRE_Paris_Fev',lang:'fr',p:[
"Je vous adresse ma candidature au stage de Financial Analyst au sein de l'équipe Fund Management Immobilier de Tikehau Capital, à partir de février 2027. La gestion de fonds immobiliers demande de suivre finement la performance, la trésorerie et les financements de chaque véhicule, tout en rendant compte avec précision aux investisseurs et aux régulateurs. Rejoindre une plateforme d'actifs alternatifs reconnue pour son esprit entrepreneurial et son alignement d'intérêts avec ses clients serait pour moi une étape décisive.",
P2FR+" Concrètement, je construis des propositions d'allocation pour les clients en assurance vie et PER, je prépare les présentations de stratégie patrimoniale utilisées par les conseillers et je rédige des notes d'analyse et des dossiers d'audit client à l'aide de workflows IA. Je connais bien les SCPI et les supports immobiliers proposés aux particuliers, ce qui me donne un premier regard concret sur la façon dont un fonds immobilier est présenté et suivi.",
ESSCA+" "+ALGO+" Ces projets m'ont appris à construire des prévisions, à suivre une performance dans le temps et à présenter des résultats de façon claire, des compétences directement utiles pour le suivi de performance des fonds, les plans de trésorerie et la préparation des présentations aux banques lors de la mise en place de nouveaux financements.",
COMFR,"Je suis disponible à partir de février 2027 pour une durée de six mois.",
"Organisé, rigoureux et doté d'un bon sens relationnel, je serais ravi de vous exposer ma motivation lors d'un entretien."]},

];
let ok=true;
for(const l of L){
 const fr=l.lang==='fr';
 const paras=[fr?"Madame, Monsieur,":"Dear Hiring Team,",...l.p,fr?FINFR:"Yours sincerely,","","Gonzague GROS-DUBOIS"];
 const text=paras.join('\n');
 const hy=(text.match(/[A-Za-zÀ-ÿ]+-[A-Za-zÀ-ÿ]+/g)||[]).filter(x=>x!=='GROS-DUBOIS');
 const bad=text.match(/[—–]|avenant|amendment|écourter|shorten|Sharpe|gré à gré|over the counter/gi);
 console.log(l.f,'words',text.split(/\s+/).length,'hy',hy.join(','),'bad',bad);
 if(hy.length||bad) ok=false;
 const doc=new Document({sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1134,bottom:1134,left:1134,right:1134}}},
  children:paras.map(t=>new Paragraph({alignment:AlignmentType.JUSTIFIED,spacing:{after:200},children:[new TextRun({text:t,font:'Arial',size:22})]}))}]});
 Packer.toBuffer(doc).then(b=>fs.writeFileSync(OUT+l.f+'.docx',b));
}
console.log('OK',ok);
