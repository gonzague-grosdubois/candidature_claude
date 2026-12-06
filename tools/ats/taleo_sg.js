// Taleo Société Générale (socgen.taleo.net) : page « Pièces jointes » en 1 appel.
// Après file_upload + bouton « Joindre », sélectionne UNIQUEMENT les fichiers dont le nom matche, CV = premier match.
window.TL = {
  async select(cvRe, lmRe) {
    const sleep = ms => new Promise(r => setTimeout(r, ms));
    const rows = [...document.querySelectorAll('tr')].filter(t => t.querySelectorAll('input[type=checkbox]').length === 2);
    for (const r of rows) { if (cvRe.test(r.innerText) || (lmRe && lmRe.test(r.innerText))) continue;
      for (const c of r.querySelectorAll('input[type=checkbox]')) if (c.checked) { c.click(); await sleep(150); } }
    const cv = rows.find(r => cvRe.test(r.innerText)), lm = lmRe && rows.find(r => lmRe.test(r.innerText));
    if (cv) for (const c of cv.querySelectorAll('input[type=checkbox]')) if (!c.checked) { c.click(); await sleep(300); }
    if (lm) { const [rel] = lm.querySelectorAll('input[type=checkbox]'); if (!rel.checked) rel.click(); }
    return 'pièces : ' + rows.length + '/25 ; cochées : ' + rows.filter(r => [...r.querySelectorAll('input[type=checkbox]')].some(c => c.checked)).map(r => r.innerText.replace(/\s+/g, ' ').trim().slice(0, 50)).join(' | ');
  },
  click(label) { const b = [...document.querySelectorAll('input[type=button],input[type=submit],button')].find(b => (b.value || b.innerText).trim() === label); if (!b) return 'absent: ' + label; setTimeout(() => b.click(), 100); return 'cliqué ' + label; }
};
'TL prêt';
// Flux : jobapply.ftl?job=<réf> → TL.click('I have read') (ou « J'ai lu ») → upload → TL.select(/CV_ciblé/, /Lettre_ciblée/) → TL.click('Save and Continue') → … → TL.click('Submit') ; succès = titre « Your submission ».
// Quota 25 plein : la suppression est refusée par le contrôle de sécurité → CV seul (choix Gonzi) ou Gonzi supprime lui-même.
