import content3 as CC
TILES=[('IT','Income Tax','ITR · Advance tax · Audit'),('GST','GST','Returns · ITC · Payments'),('TDS','TDS &amp; TCS','Deposits · Returns · Certificates'),('MCA','ROC &amp; MCA','Companies Act filings'),('LLP','LLP','Forms 8 · 11 · Events'),('PT','West Bengal PT','Enrolment · Payments'),('EPF','EPFO','ECR · PF contributions'),('ESI','ESIC','Contributions · Records'),('LAB','Labour &amp; Employment','Wages · Welfare Fund · POSH'),('OTH','Other Compliance','Licences · RBI · DGFT')]
def panel():
    n={}
    for r in CC.R: n[r['c']]=n.get(r['c'],0)+1
    t=''.join('<a class="ccp-t" href="master-compliance-calendar.html#dept=%s"><b>%s</b><span>%s</span><i>%d entries</i></a>'%(c,a,b,n.get(c,0)) for c,a,b in TILES)
    ch=('<a class="ccp-c up" href="master-compliance-calendar.html#view=30">Upcoming</a><a class="ccp-c td" href="master-compliance-calendar.html#view=0">Due Today</a>'
        '<a class="ccp-c ov" href="master-compliance-calendar.html#view=over">Overdue</a><a class="ccp-c ok" href="client-login.html" title="Completion status is recorded for clients in the Client Portal">Completed</a>')
    return ('<div class="ccp-card"><div class="ccp-h"><h2>MADIVA Compliance Centre</h2><p>Centralised statutory obligations and regulatory updates</p></div>'
            '<div class="ccp-g">%s</div><div class="ccp-f"><h3>Calendar filters</h3><div class="ccp-cs">%s</div>'
            '<a class="ccp-all" href="master-compliance-calendar.html">Open Master Statutory Compliance Calendar</a></div>'
            '<p class="ccp-n">Dates and applicability are shown with their verification status. Confirm on the official portal before filing.</p></div>')%(t,ch)
