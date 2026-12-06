// Workday (myworkdayjobs) : remplissage « My Information » en 1 appel javascript_tool.
// Ensuite seuls les champs de recherche (source, école, diplôme, field of study, skills) demandent des vrais clics.
// Coller tel quel dans javascript_tool sur la page applyManually une fois connecté.
(async()=>{
  await new Promise(r=>setTimeout(r,1500));
  const S=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;
  const set=(sfx,v)=>{const e=document.querySelector('[id$="'+sfx+'"]'); if(!e||e.value===v) return; e.focus(); S.call(e,v); ['input','change','blur'].forEach(t=>e.dispatchEvent(new Event(t,{bubbles:true})));};
  set('legalName--firstName','Gonzague'); set('legalName--lastName','GROS-DUBOIS');
  set('address--addressLine1','2 avenue Pasteur'); set('address--city','Mareil-Marly'); set('address--postalCode','78750');
  set('phoneNumber--phoneNumber','783871857');
  // Radio « déjà travaillé chez X ? » = No
  const no=[...document.querySelectorAll('input[type=radio]')].find(r=>(document.querySelector('label[for="'+r.id+'"]')||{}).innerText==='No'); if(no&&!no.checked) no.click();
  return 'ok chips='+[...document.querySelectorAll('[data-automation-id=selectedItem]')].map(c=>c.innerText).join(',');
})();
// Page 2 (My Experience) : GPA + années en setter (pas de clic) :
//   set('--gradeAverage','3.5/4'); set('firstYearAttended-dateSectionYear-input','2022'); set('lastYearAttended-dateSectionYear-input','2028');
// Suivant : document.querySelector('[data-automation-id=pageFooterNextButton]').click()  (fonctionne chez OCBC)
// Submit final : setTimeout(()=>...click(),100) pour éviter l'erreur « target navigated ».
// Vérif d'étape sans capture : document.querySelector('[data-automation-id=progressBarActiveStep]').innerText
