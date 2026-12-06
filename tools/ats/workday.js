// Bibliothèque Workday à injecter en 1 appel javascript_tool (coller tout le fichier, puis appeler WD.*).
// But : remplacer les dizaines de clics pilotés par le modèle par des appels JS déterministes.
// Chaque fonction renvoie un état texte court (pas besoin de capture).
window.WD = (() => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const S = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
  const $ = sfx => document.querySelector(`[id$="${sfx}"]`);
  const fire = (e, types) => types.forEach(t => e.dispatchEvent(new Event(t, { bubbles: true })));
  const key = (e, k, code) => ['keydown', 'keypress', 'keyup'].forEach(t =>
    e.dispatchEvent(new KeyboardEvent(t, { key: k, code: k, keyCode: code, which: code, bubbles: true })));
  const text = (sfx, v) => { const e = $(sfx); if (!e || e.value === v) return !!e; e.focus(); S.call(e, v); fire(e, ['input', 'change', 'blur']); e.blur(); return true; };
  const chips = () => [...document.querySelectorAll('[data-automation-id=selectedItem]')].map(c => c.innerText.trim());
  const step = () => (document.querySelector('[data-automation-id=progressBarActiveStep]') || {}).innerText?.replace(/\n/g, ' ') || location.pathname;
  const options = () => [...document.querySelectorAll('[role=option], [data-automation-id=promptOption]')].filter(o => o.offsetParent);

  // Champ de recherche Workday (source, école, field of study, skills, indicatif) : saisie + Entrée + clic sur l'option.
  async function pick(sfxOrEl, query, optionRe) {
    const e = typeof sfxOrEl === 'string' ? $(sfxOrEl) : sfxOrEl; if (!e) return 'pick: champ introuvable ' + sfxOrEl;
    e.scrollIntoView({ block: 'center' }); e.focus(); e.click(); await sleep(300);
    S.call(e, query); fire(e, ['input']); key(e, 'Enter', 13); await sleep(1500);
    const re = optionRe instanceof RegExp ? optionRe : new RegExp('^' + (optionRe || query), 'i');
    let o = options().find(x => re.test(x.innerText.trim()));
    if (!o) return 'pick: aucune option ' + re + ' (options: ' + options().slice(0, 5).map(x => x.innerText.trim()).join(' / ') + ')';
    (o.querySelector('input[type=radio],input[type=checkbox]') || o).click(); await sleep(500);
    document.body.click(); return 'pick ok: ' + chips().join(',');
  }
  // Menu déroulant (bouton aria-haspopup=listbox) : ouvre et clique l'option au texte exact.
  async function select(btn, optText) {
    if (typeof btn === 'string') btn = $(btn); if (!btn) return 'select: bouton introuvable';
    btn.scrollIntoView({ block: 'center' }); btn.click(); await sleep(600);
    const o = options().find(x => x.innerText.trim() === optText);
    if (!o) return 'select: option absente ' + optText;
    o.click(); await sleep(400); return 'select ok: ' + btn.innerText.trim();
  }
  // Bouton par libellé de question (ex. « US, UK or EU PERSON »).
  const btnByLabel = re => [...document.querySelectorAll('button[aria-haspopup=listbox]')]
    .find(b => re.test((b.closest('[data-automation-id^=formField]') || b.parentElement.parentElement).innerText));
  const lab = x => (document.querySelector(`label[for="${x.id}"]`) || {}).innerText?.trim() || '';
  const grp = x => (x.closest('fieldset') || x.closest('[data-automation-id^=formField]') || x.closest('[role=group]') || document.body).innerText;
  // Radio : option `label` dans le groupe dont la question matche re ; à défaut, le seul groupe Yes/No de la page.
  const radio = (re, label) => { const rs = [...document.querySelectorAll('input[type=radio]')].filter(x => lab(x) === label); const r = rs.find(x => re.test(grp(x))) || (rs.length === 1 ? rs[0] : null); if (r && !r.checked) r.click(); return !!r && r.checked; };
  // Case : libellé (label for) qui matche re, sinon question du groupe, sinon la seule case de la page (consentement).
  const check = re => { const cs = [...document.querySelectorAll('input[type=checkbox]')]; const c = cs.find(x => re.test(lab(x))) || cs.find(x => re.test(grp(x))) || (cs.length === 1 ? cs[0] : null); if (c && !c.checked) c.click(); return !!c && c.checked; };

  async function info(p) {
    await sleep(1000);
    text('legalName--firstName', p.firstName); text('legalName--lastName', p.lastName);
    text('address--addressLine1', p.address); text('address--city', p.city); text('address--postalCode', p.postalCode);
    text('phoneNumber--phoneNumber', p.phoneLocal);
    const r = radio(/previously worked|worked (for|with)|current or former employee/i, 'No');
    let src = chips().some(c => /efinancial/i.test(c)) ? 'src déjà ok' : await pick('source--source', 'eFinancial', /efinancial/i);
    let ph = chips().some(c => /\+33/.test(c)) ? 'tel ok' : await pick('phoneNumber--countryPhoneCode', 'France', /France \(\+33\)/);
    return `info: radio=${r} | ${src} | ${ph}`;
  }
  async function edu(p, skills = ['Risk Management']) {
    text('--gradeAverage', p.gpa); text('firstYearAttended-dateSectionYear-input', p.eduFrom); text('lastYearAttended-dateSectionYear-input', p.eduTo);
    const out = [];
    out.push(chips().includes(p.schoolFallback) ? 'école ok' : await pick('--school', 'ESSCA', /ESSCA/i));
    if (/aucune option/.test(out[0])) out[0] = await pick('--school', p.schoolFallback, new RegExp('^' + p.schoolFallback + '$', 'i'));
    out.push(await select($('--degree'), p.degree));
    out.push(chips().includes(p.fieldOfStudy) ? 'field ok' : await pick('--fieldOfStudy', p.fieldOfStudy, new RegExp('^' + p.fieldOfStudy + '$', 'i')));
    for (const s of skills) if (!chips().includes(s)) out.push(await pick('skills--skills', s, new RegExp('^' + s + '$', 'i')));
    return 'edu: ' + out.join(' | ');
  }
  const files = () => [...document.querySelectorAll('[data-automation-id=file-upload-item-name]')].map(f => f.innerText.trim());
  function next() { const b = document.querySelector('[data-automation-id=pageFooterNextButton]'); if (!b) return 'next: pas de bouton'; setTimeout(() => b.click(), 50); return 'next cliqué'; }
  return { text, pick, select, btnByLabel, radio, check, info, edu, files, chips, step, next, sleep };
})();
'WD prêt';
// Utilisation type (3 à 6 appels au lieu de 25) :
//  1) coller workday.js + `await WD.info(P)` (P = contenu de profile.json)
//  2) WD.next() ; puis file_upload (CV + lettre) ; `await WD.edu(P,['Risk Management'])` ; WD.next()
//  3) questions : `await WD.select(WD.btnByLabel(/EU PERSON/i),'Yes'); WD.check(/EU person/)` ; WD.next()
//  4) consentement : WD.check(/accept/i) ; WD.next() ; puis WD.next() sur Review (= Submit) ; vérifier location.pathname = jobTasks/completed
// Testé OK le 06/12 sur OCBC JR00011429 : info + edu + select + check en ~6 appels JS, zéro clic coordonnées (seul le login reste en clics réels).
// Si une fonction renvoie « aucune option » ou « introuvable » : seulement là, repasser en clics réels.
