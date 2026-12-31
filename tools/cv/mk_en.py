import docx
from fontfix import force_font, set_la_end
base='/home/claude/cv_out/base_en_2711.docx'
LA={'A':"Built client asset allocation proposals across life insurance and retirement plans (fund mix, risk profile, fees) and prepared the client strategy presentations used by advisors",
'B':"Drafted post-meeting wealth analysis notes and client audit files from recorded meetings, and prepared advisor briefings ahead of prospect meetings using AI workflows",
'C':"Processed and controlled client transactions across investment products (life insurance, SCPI, securities accounts), coordinating with Middle and Back Office teams for post-trade compliance checks",
'D':"Monitored markets and drafted weekly market updates and technical notes used by advisors in client meetings"}
def one(p,t):
    for i,r in enumerate(p.runs): r.text = t if i==0 else ''
def build(out,profile,b1,b2):
    d=docx.Document(base); P=d.paragraphs
    one(P[4],profile)
    for idx,k in ((31,b1),(32,b2)):
        rs=P[idx].runs; rs[0].text=LA[k]
        for r in rs[1:]: r.text=''
    for p in d.paragraphs:
        for r in p.runs:
            if r.font.name is None: r.font.name='Garamond'
    set_la_end(d, profile, 'en')
    force_font(d)
    d.save(out)
