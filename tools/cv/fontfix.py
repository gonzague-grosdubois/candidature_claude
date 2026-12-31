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
