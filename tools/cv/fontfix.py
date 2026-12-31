from docx.oxml.ns import qn
from docx.oxml import OxmlElement
def force_font(doc, font='Garamond'):
    """Tout run contenant du texte visible (hors puce) passe en `font` sur les 4 slots rFonts."""
    n=0
    for p in doc.paragraphs:
        for r in p.runs:
            t=r.text.replace('\u200b','').strip()
            if not t or t in ('●','•','▪'): continue
            rPr=r._r.get_or_add_rPr()
            rf=rPr.find(qn('w:rFonts'))
            if rf is None: rf=OxmlElement('w:rFonts'); rPr.insert(0,rf)
            for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'):
                if rf.get(qn(a))!=font: rf.set(qn(a),font); n+=1
            for a in ('w:asciiTheme','w:hAnsiTheme','w:cstheme','w:eastAsiaTheme'):
                if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    return n

import re as _re
def la_end(profile, lang):
    """Fin du stage L&A = mois avant le début du stage visé (choix de Gonzi du 31/12/2026)."""
    t=(profile or '').lower()
    if _re.search(r'\b(janvier|january|jan)\b', t): return 'Déc 2026' if lang=='fr' else 'Dec 2026'
    if _re.search(r'\b(février|fevrier|february|feb)\b', t): return 'Jan 2027'
    return 'Fév 2027' if lang=='fr' else 'Feb 2027'
def set_la_end(doc, profile, lang):
    end=la_end(profile, lang)
    for p in doc.paragraphs:
        for r in p.runs:
            if r.text.startswith('Sept 2026 - '):
                r.text='Sept 2026 - '+end; return end
    return None
