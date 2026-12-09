"""Chapters 02 and 03, adapted from ASE_Company_Overview_Economics_English.pptx.

Revenue, FX and FCF are linked to the existing deck's model constants so the
chapters cannot drift when those constants change. Historical company data and
qualifications are retained in data/company_economics_source.json.
No external libraries or network access are required to build this module.
"""
import html
import json
from pathlib import Path

import build_samples as model
import gov_val

MODEL = model.MODEL

SOURCE = json.loads((Path(__file__).parent / 'data/company_economics_source.json').read_text(encoding='utf-8'))
W, H = 1600, 600
BLUE, TEAL, NAVY, GRAY, ORANGE = 'var(--c1)', 'var(--c2)', 'var(--text-1)', '#a8b6c5', 'var(--c3)'


def esc(text):
    return html.escape(str(text), quote=True)


def text(x, y, value, size=27, fill=NAVY, weight=400, anchor='start'):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" '
            f'style="font-size:{size}px;fill:{fill};font-weight:{weight}">{esc(value)}</text>')


def lines(x, y, values, size=25, fill='var(--text-2)', weight=400, gap=33, anchor='start'):
    return ''.join(text(x, y+i*gap, v, size, fill, weight, anchor) for i, v in enumerate(values))


def rect(x, y, w, h, fill, radius=0, stroke='none'):
    # 12/09 polish: the near-white boxes (#edf3fa, #f4f6f9) vanished on a projector; firmer fill plus a thin edge
    if fill in ('#edf3fa', '#f4f6f9') and stroke == 'none':
        return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{radius}" '
                f'style="fill:{"#e3ebf8" if fill == "#edf3fa" else "#e9eef5"};stroke:{"#b7c9ea" if fill == "#edf3fa" else "#c9d3e0"};stroke-width:1.5"/>')
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{radius}" style="fill:{fill};stroke:{stroke}"/>'


def line(x1, y1, x2, y2, stroke='var(--grid)', width=1.5, dash=''):
    return (f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'style="stroke:{stroke};stroke-width:{width};stroke-dasharray:{dash or "none"}"/>')


def group(body, step=1, fx='fade'):
    return f'<g data-step="{step}" data-fx="{fx}">{body}</g>'


def svg(body, label):
    return f'<svg class="ce-svg" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}">{body}</svg>'


def banner(body, headline):
    return body + rect(20, 528, 1560, 58, '#edf3fa', 8) + text(42, 566, headline, 28, NAVY, 600)


def note(slide, extra=''):
    updated = {
        3: ['LEAP contains advanced packaging and leading testing. CPO is separately classified within LEAP and must not be double counted. Mainstream FCBGA can also serve AI peripheral applications.',
            f"Sources: supplied packaging portfolio and {MODEL['source_file']}, Sales-buildup. Annual LEAP / ATM = row 8 divided by rows 7 + 8: {MODEL['leap_mix'][0]*100:.1f}% in 2024, {MODEL['leap_mix'][1]*100:.1f}% in 2025 and {MODEL['leap_mix'][2]*100:.1f}% in 2026E. 3Q26 model share is {MODEL['q3_2026_leap_mix']*100:.1f}%, from BR8 / (BR7 + BR8), not an exact company-reported split."],
        7: ['The volume assumption rises from 750 thousand wafers in 2026E to 1.655 million in 2027E. Qualified capacity and TSMC order allocation determine how much demand ASE captures. The 2025 figure is a modeled allocation, not separately disclosed company revenue.',
            f"Sources: {MODEL['source_file']}, Sales-buildup rows 10, 66 and 97. Annual revenue is the saved row-10 value and growth is calculated from that series. ASP is the model's direct US$/wafer assumption in row 97, not annual NT$ revenue divided by an annual average FX. Quarterly timing and FX can cause those measures to differ. Revenue uses the same series as 3-6. This research thesis does not represent confirmed orders."],
        8: ["", ''],  # 4-2 notes: script_edit.md
        10: ["Slide 3-7 showed ATM gross margin passing 30 percent this quarter. Does it hold? "
             f"Click one: LEAP's share of ATM revenue rises from {MODEL['leap_mix'][1]*100:.1f} percent in 2025 to {MODEL['leap_mix'][4]*100:.1f} percent in 2028. "
             f"Click two: on the same annual model basis, ATM gross margin rises from {MODEL['atm_gross_margin'][1]*100:.1f} to {MODEL['atm_gross_margin'][4]*100:.1f} percent. "
             "Click three: three reasons they move together: a richer product mix, a wider service scope as full-process grows, and fixed costs spread over more volume. "
             "These two lines move together in our forecast; we do not claim to measure the cause. Materials, yield and depreciation matter too.", ''],
        11: [f"The capex cycle absorbs cash before the new capacity fully contributes. Free cash flow is negative in 2025–27E and NT${MODEL['fcf'][-1]/1000:.1f}bn in 2028E, below that year's NT${MODEL['dividends_paid'][-1]/1000:.1f}bn cash dividends. This is conditional on the team model assumptions.",
             'Sources: shared repository model, gov_val.FCF and DIV_PAID; Model (C) row 173 = operating cash flow (row 163) plus all investing cash flow (row 171). The definition matches chapter 6-2. This is neither OCF minus only capex nor free cash flow to the firm. 2027E capex of NT$400bn is supported by the chapter 07 DCF notes.'],
    }
    original = updated.get(slide, SOURCE['slides'][slide-1]['notes'])
    if slide in updated:
        extra = ''
    return ''.join(f'<p>{esc(p)}</p>' for p in original if p.strip()) + (f'<p>{esc(extra)}</p>' if extra else '')


def swatches(items):
    return ''.join(f'<span><i style="background:{color}"></i>{esc(name)}</span>' for name, color in items)


def chain_chart():
    body = ''
    nodes = [
        ('IC design', ['Chip architecture', 'and design'], ['NVIDIA / AMD', 'Broadcom / MediaTek']),
        ('Wafer fabrication', ['Front-end', 'manufacturing'], ['TSMC / Samsung', 'Intel Foundry']),
        ('Packaging & testing', ['Back-end', 'manufacturing (OSAT)'], ['ASE / Amkor', 'JCET / PTI']),
        ('System integration', ['System and', 'module assembly'], ['USI / Foxconn', 'Quanta']),
    ]
    for k, (name, what, firms) in enumerate(nodes):
        x = 20 + k*400
        col = BLUE if k == 2 else NAVY
        part = rect(x, 48, 355, 250, '#edf3fa' if k == 2 else '#f4f6f9', 10)
        part += text(x+22, 90, f'0{k+1}', 25, col, 600)
        part += text(x+177.5, 137, name, 28, col, 700, 'middle')
        part += lines(x+177.5, 178, what, 25, anchor='middle')
        part += lines(x+177.5, 252, firms, 23, col, gap=29, anchor='middle')
        if k<3:
            part += line(x+362, 176, x+390, 176, GRAY, 3)
            part += f'<path d="M{x+383},169 L{x+392},176 L{x+383},183" style="fill:none;stroke:{GRAY};stroke-width:3"/>'
        body += group(part, 1 if k<2 else 2)
    body += group(text(65, 372, 'Packaging', 32, BLUE, 700)+lines(65, 415, ['Die integration, interconnection, protection', 'and thermal management'], 27), 3)
    body += group(text(865, 372, 'Testing', 32, TEAL, 700)+lines(865, 415, ['Wafer probing, final testing', 'and reliability verification'], 27), 3)
    return svg(banner(body, 'ASE provides back-end services and cooperates with foundries in advanced packaging'), 'ASE in the semiconductor value chain')


def structure_chart():
    body = rect(20, 24, 480, 102, NAVY, 8)+text(260, 68, 'ASE Technology Holding', 31, '#fff', 700, 'middle')+text(260, 105, '3711 TT', 25, '#fff', anchor='middle')
    body += line(260,126,260,160)+line(138,160,382,160)+line(138,160,138,182)+line(382,160,382,182)
    for x, title, firms, desc, gm, color in [(20,'ATM','ASE / SPIL',['Semiconductor','packaging & testing'],'30.6%',BLUE),(270,'EMS','USI',['Electronics','manufacturing services'],'8.3%',NAVY)]:
        body += group(rect(x,182,230,184,'#edf3fa',8)+text(x+115,223,title,31,color,700,'middle')+text(x+115,262,firms,25,color,600,'middle')+lines(x+115,302,desc,21,anchor='middle'),1)
        body += group(text(x+115,452,gm,50,color,700,'middle')+text(x+115,487,title+' gross margin',23,anchor='middle'),2)
    body += text(20,395,'3Q26 segment gross margin',24)
    body += line(550,20,550,495)
    rows = SOURCE['segment_mix']
    for field, title, top, step in [('revenue','Revenue mix',52,1),('gross_profit','Gross profit mix (estimated)',290,2)]:
        body += text(590, top-12, title,28,NAVY,600)
        for i,row in enumerate(rows):
            y=top+10+i*31; vals=row[field]; x=790; scale=725/sum(vals)
            part=text(590,y+21,row['period'],22,weight=600 if i==5 else 400)
            for j,(v,color) in enumerate(zip(vals,[BLUE,NAVY,GRAY])):
                width=v*scale;part+=rect(x,y,width,24,color)
                if j<2:part+=text(x+width/2,y+18,f'{v:.1f}%',21,'#fff',600,'middle')
                x+=width
            part+=text(1530,y+20,f'{vals[2]:.1f}%',20)
            body+=group(part,step)
    return svg(banner(body, 'ATM contributes 63.6% of revenue and an estimated 84.8% of gross profit in 9M26'), 'ASE group structure, revenue and estimated gross profit mix')


def portfolio_chart():
    body=rect(20,18,1560,64,NAVY,8)+text(800,60,'ATM: assembly, testing and materials',34,'#fff',700,'middle')
    for x,heading,color,titles,details in [
        (20,'LEAP',TEAL,['Leading packaging','Leading testing'],[['TSMC oS outsourcing / Full-process','FOCoS, FOCoS-Bridge and other advanced packaging'],['Advanced wafer probing (CP)','and final testing (FT)']]),
        (820,'Non-LEAP',NAVY,['Mainstream packaging','Mainstream testing & others'],[['Wire bonding, mainstream FCBGA / flip chip,','QFN, SiP and related services'],['Mainstream testing, materials','and other services']]),
    ]:
        part=text(x+24,142,heading,38,color,700)
        share=MODEL['q3_2026_leap_mix'] if heading=='LEAP' else 1-MODEL['q3_2026_leap_mix']
        part+=text(x+400,140,f'{share*100:.1f}% of ATM in 3Q26',23,color,600)
        for j in range(2):part+=text(x+24,208+j*135,titles[j],29,NAVY,600)+lines(x+24,249+j*135,details[j],25)
        body+=group(part,1 if x==20 else 2)
    body+=line(800,115,800,465)
    body+=group(text(44,493,f"Annual LEAP / ATM: {MODEL['leap_mix'][0]*100:.1f}% in 2024, {MODEL['leap_mix'][1]*100:.1f}% in 2025 and {MODEL['leap_mix'][2]*100:.1f}% in 2026E",29,TEAL,600),3)
    return svg(banner(body,'Mainstream FCBGA also serves AI peripheral applications'), 'Packaging and testing portfolio and LEAP classification')


def applications_chart():
    years=['1Q25','2Q25','3Q25','4Q25','1Q26','2Q26','3Q26']
    communications=[48,46,45,45,43,41,38]; computing=[22,24,25,25,27,30,34]
    x0,x1,yt,yb=85,1115,48,450
    body=''
    for v in [0,25,50,75,100]:
        y=yb-(yb-yt)*v/100;body+=line(x0,y,x1,y)+text(x0-15,y+8,f'{v}%',22,anchor='end')
    for k,yr in enumerate(years):
        x=115+k*144;base=0;part=''
        for val,color in zip([communications[k],computing[k],100-communications[k]-computing[k]],[GRAY,TEAL,'#739bc4']):
            height=(yb-yt)*val/100;y=yb-(yb-yt)*(base+val)/100
            part+=rect(x,y,88,height,color)+text(x+44,y+height/2+9,f'{val}%',26,'#fff' if color==TEAL else NAVY,600,'middle');base+=val
        body+=group(part,1)+text(x+44,486,yr,25,anchor='middle')
    body+=group(line(1150,35,1150,490)+text(1200,112,'Computing',30,TEAL,600)+text(1200,174,'22% to 34%',43,TEAL,700)+lines(1200,226,['AI / HPC demand','supports the rising share'],25)+text(1200,334,'Communications',28,NAVY,600)+text(1200,389,'48% to 38%',40,NAVY,700)+lines(1200,440,['Still the largest market','in 3Q26'],25),2)
    return svg(banner(body,'Communications and computing together account for 72% of ATM revenue in 3Q26'),'ATM revenue by application, 1Q25 to 3Q26')


def business_chart():
    body=''
    for k,(name,detail) in enumerate([('Customers','Fabless / foundry / IDM'),('ASE','Packaging & testing'),('Service revenue','Packaging & testing fees')]):
        x=25+540*k;color=TEAL if k==1 else NAVY
        part=rect(x,30,470,122,color if k==1 else '#edf3fa',8)
        part+=text(x+235,80,name,34,'#fff' if k==1 else color,700,'middle')+text(x+235,123,detail,25,'#fff' if k==1 else color,anchor='middle')
        if k<2:part+=text(x+505,107,'›',62,GRAY,700,'middle')
        body+=group(part,1)
    for i,(head,sub,detail) in enumerate([
        ('Technology expertise','Faster time to market',['Integrated expertise lowers','development barriers and','accelerates product launches']),
        ('Capital efficiency','Lower capital burden',['Shared equipment and scale','reduce customers’ need for','in-house investment']),
        ('Capacity flexibility','Flexible outsourcing volumes',['Qualified capacity supplements','foundry and IDM resources','as demand changes']),
    ]):
        x=40+540*i
        part=text(x,246,f'0{i+1}',27,TEAL,700)+text(x,290,head,32,NAVY,700)+text(x,337,sub,27,TEAL,600)+lines(x,390,detail,26,gap=34)
        body+=group(part,2+i)
    return svg(banner(body,'Specialization and shared capacity help customers focus capital on their core activities'),'ASE business model and the economics of outsourcing')


def drivers_chart():
    body=text(800,60,'Revenue = price × quantity',43,NAVY,700,'middle')
    for x,head,color,qs,ps in [
        (30,'Packaging',BLUE,['Packaging volume','End-market and outsourcing demand','Capacity and utilization'],['Packaging ASP','Technical complexity and process scope','Market supply and demand']),
        (830,'Testing',TEAL,['Billable test volume','Shipments, test duration and frequency','Tester capacity and utilization'],['Testing rate','Complexity and equipment specifications','Market supply and demand']),
    ]:
        body+=rect(x,104,740,65,color,8)+text(x+25,148,head,34,'#fff',700)
        for i,(letter,values) in enumerate([('Q',qs),('P',ps)]):
            y=230+i*159
            part=text(x+20,y,letter,51,color,700)+text(x+102,y-4,values[0],31,NAVY,600)+lines(x+102,y+39,values[1:],25,gap=33)
            body+=group(part,1+i)
    return svg(banner(body,'A richer service mix can lift revenue without a price increase for the same product'),'Packaging and testing revenue drivers')


def revenue_chart(key, color, right, maxrev, maxgrowth):
    vals=model.NT[key];growth=[None]+[(vals[i]/vals[i-1]-1)*100 for i in range(1,4)]
    left,rightedge,top,bottom=130,1000,75,455
    sy=lambda v:bottom-(bottom-top)*v/maxrev
    gy=lambda v:bottom-(bottom-top)*v/maxgrowth
    body=text(left,30,'Revenue (NT$mn)',25,NAVY,600)+text(rightedge,30,'YoY growth',23,ORANGE,600,'end')
    for i in range(5):
        v=maxrev*i/4;y=sy(v)
        body+=line(left,y,rightedge,y)+text(left-18,y+8,f'{v*1000:,.0f}',23,anchor='end')+text(rightedge+18,y+8,f'{maxgrowth*i/4:g}%',22,ORANGE)
    centers=[230,460,690,920]
    for i,(x,v) in enumerate(zip(centers,vals)):
        y=sy(v/1000)
        body+=group(rect(x-62,y,124,bottom-y,color,5)+text(x,y-17,f'{v:,.0f}',30,NAVY,700,'middle'),1)
        body+=text(x,bottom+41,model.YEARS[i],26,anchor='middle')
    pts=[(centers[i],gy(growth[i])) for i in range(1,4)]
    path='M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts)
    part=f'<path d="{path}" style="fill:none;stroke:{ORANGE};stroke-width:4"/>'
    for i,(x,y) in enumerate(pts,1):
        part+=f'<circle cx="{x}" cy="{y:.2f}" r="6" style="fill:{ORANGE}"/>'
        part+=rect(x-76,y-52,152,40,'#fff',5)+text(x,y-23,f'+{growth[i]:.1f}%',26,ORANGE,600,'middle')
    body+=group(part,2)+line(1100,36,1100,490)+group(right,3)
    return body


def os_chart(wafers):
    vals=model.NT['WoS'];vol26,vol27=wafers[2:4]
    asp26,asp27=MODEL['os_asp_usd'][2:4]
    right=text(1150,78,'Volume drives growth',32,BLUE,700)+lines(1150,125,['TSMC expansion increases','downstream outsourcing demand'],25)
    right+=text(1150,234,f'{vol26:,.0f} to {vol27:,.0f}',42,BLUE,700)+text(1150,275,"oS wafers (’000), 2026E to 2027E",23)+text(1150,314,f'+{(vol27/vol26-1)*100:.1f}% volume',29,BLUE,600)
    right+=text(1150,397,f'US${asp26:,.0f} to {asp27:,.0f}',33,NAVY,700)+text(1150,439,f'Model ASP per wafer, +{(asp27/asp26-1)*100:.1f}%',24)
    body=revenue_chart('WoS',BLUE,right,240,240)
    return svg(banner(body,f'oS adds NT${vals[2]-vals[1]:,.0f}mn of revenue in 2027E'),'oS revenue and year-on-year growth using the shared model')


def full_chart():
    # 12/07: revenue bars removed (already on 3-6); the slide now shows only who orders full-process.
    # 12/08: heading, sub-heading and bottom banner removed (they repeated the title and the caveat);
    #        the 65% is a brace on the two CPU bars, drawn like the braces on 4-1.
    firms=[('AMD Venice CPU',110),('NVIDIA Vera CPU',58),('Broadcom Tomahawk 6',40),('AWS / Annapurna',36),('Marvell',14)]
    total=sum(v for _,v in firms); cpu=firms[0][1]+firms[1][1]
    x0,scale=370,720/firms[0][1]
    y0,rh,bh=20,128,58
    body=''
    for i,(name,val) in enumerate(firms):
        y=y0+i*rh; w=val*scale; color=TEAL if i<2 else 'var(--muted)'
        # 12/09: bars grow from the left (as on 2-2 / 7-2); names fade in, values follow the bar
        st=1 if i<2 else 2; d=(i if i<2 else i-2)*.1
        body+=group(text(x0-26,y+bh/2+11,name,30,NAVY,700 if i<2 else 400,'end'),st)
        body+=f'<g data-step="{st}" data-fx="grow-x" data-delay="{d:.2f}">{rect(x0,y,w,bh,color,4)}</g>'
        body+=f'<g data-step="{st}" data-fx="fade" data-delay="{d+.7:.2f}">{text(x0+w+18,y+bh/2+10,f"{val/total*100:.1f}%  ({val}k)",28,NAVY,600)}</g>'
    # brace over the two CPU rows, right of the longest label
    bx=x0+firms[0][1]*scale+250; yt,yb=y0+4,y0+rh+bh-4; ym=(yt+yb)/2; bw=20
    d=(f"M{bx:.1f},{yt:.1f} C{bx+bw:.1f},{yt:.1f} {bx:.1f},{ym:.1f} {bx+bw:.1f},{ym:.1f} "
       f"C{bx:.1f},{ym:.1f} {bx+bw:.1f},{yb:.1f} {bx:.1f},{yb:.1f}")
    brace=(f'<path d="{d}" style="fill:none;stroke:{TEAL};stroke-width:3.5;stroke-linecap:round"/>'
           +text(bx+bw+16,ym+6,f'{cpu/total*100:.0f}%',60,TEAL,800)
           +text(bx+bw+18,ym+44,'server CPUs',26,TEAL,600))
    body+=f'<g data-step="1" data-fx="fade" data-delay=".9">{brace}</g>'
    return svg(body,'ASE full-process customer shipment assumptions, 2027E')


def margins_chart():
    years=['2021','2022','2023','2024','2025','1Q26','2Q26','3Q26']
    xs=[95,225,355,485,615,795,925,1055]
    sy=lambda v:465-(v-10)/25*365
    body=''
    for v in [10,15,20,25,30,35]:
        y=sy(v);body+=line(80,y,1100,y,TEAL if v==30 else 'var(--grid)',1.5,'8 7' if v==30 else '')+text(50,y+8,f'{v}%',23,anchor='end')
    body+=line(705,75,705,478,'var(--grid)',1.5,'5 6')
    for row in SOURCE['peer_margin']:
        name,color,vals=row['name'],row['color'],row['values']
        part=''
        for start,end in [(0,5),(5,8)]:
            path='M'+' L'.join(f'{xs[i]},{sy(vals[i]):.2f}' for i in range(start,end))
            part+=f'<path d="{path}" style="fill:none;stroke:{color};stroke-width:{5 if name=="ASE ATM" else 3}"/>'
        for i,v in enumerate(vals):
            part+=f'<circle cx="{xs[i]}" cy="{sy(v):.2f}" r="{6 if name=="ASE ATM" else 4}" style="fill:{color}"/>'
            if name=='ASE ATM':part+=text(xs[i],sy(v)-19,f'{v:.1f}%',25,color,600,'middle')
        if name!='ASE ATM':
            label_y=sy(vals[-1])+({'Amkor':-10,'JCET':25}.get(name,9))
            part+=line(1062,sy(vals[-1]),1070,label_y-8,color,1.5)+text(1075,label_y,f'{vals[-1]:.1f}%',24,color,600)
        body+=group(part,1 if name=='ASE ATM' else 2)
    for x,yr in zip(xs,years):body+=text(x,497,yr,23,anchor='middle')
    body+=text(355,55,'Full year',23,anchor='middle')+text(925,55,'Quarterly',23,anchor='middle')
    right=text(1200,107,'30.6%',57,BLUE,700)+lines(1200,153,['3Q26 ATM gross margin','12.3 pp above Amkor'],25)
    for y,title,desc in [(275,'Service mix',['Service scope and materials']),(367,'Scale and utilization',['Fixed-cost absorption']),(459,'Technology and pricing',['Barriers and service value'])]:right+=text(1200,y,title,28,NAVY,600)+lines(1200,y+36,desc,24)
    body+=group(line(1150,60,1150,500)+right,3)
    return svg(banner(body,'3Q26 ATM gross margin exceeds all annual values shown and leads this peer group'),'Annual and quarterly gross margins, with separate reporting periods')


def mix_chart():
    x0,x1,yt,yb=100,1030,75,450
    sy=lambda p:yb-(yb-yt)*p
    gm_y=lambda p:yb-(yb-yt)*p/.4
    mix=MODEL['leap_mix'];gm=MODEL['atm_gross_margin'];xs=[190,380,570,760,950]
    body=text(x0,30,'ATM revenue mix',26,NAVY,600)+text(x1,30,'ATM gross margin',24,ORANGE,600,'end')
    for v in [0,.25,.5,.75,1]:
        y=sy(v)
        body+=line(x0,y,x1,y)+text(x0-18,y+8,f'{v*100:.0f}%',22,anchor='end')
        body+=text(x1+15,y+8,f'{v*40:.0f}%',22,ORANGE)
    for x,yr,share in zip(xs,MODEL['years'],mix):
        part=rect(x-51,yt,102,yb-yt,GRAY,3)+rect(x-51,sy(share),102,yb-sy(share),TEAL,3)
        part+=text(x,sy(share)-18,f'{(1-share)*100:.1f}%',25,NAVY,600,'middle')
        if share>.1:
            part+=text(x,sy(share/2)+9,f'{share*100:.1f}%',25,'#fff',700,'middle')
        else:
            part+=text(x,yb+20,f'{share*100:.1f}%',23,TEAL,600,'middle')
        body+=group(part,1)+text(x,501,yr,25,anchor='middle')
    path='M'+' L'.join(f'{x},{gm_y(v):.2f}' for x,v in zip(xs,gm))
    curve=f'<path d="{path}" style="fill:none;stroke:{ORANGE};stroke-width:4"/>'
    for x,v in zip(xs,gm):
        y=gm_y(v)
        curve+=f'<circle cx="{x}" cy="{y:.2f}" r="6" style="fill:{ORANGE}"/>'
        curve+=rect(x-55,y-52,110,39,'#fff',4)+text(x,y-24,f'{v*100:.1f}%',25,ORANGE,600,'middle')
    body+=group(curve,2)+line(1130,35,1130,507)
    right=text(1170,80,f'{mix[1]*100:.1f}% to {mix[-1]*100:.1f}%',38,TEAL,700)+lines(1170,123,['LEAP / ATM, 2025 to 2028E'],24)
    for y,title,detail in [(240,'Product mix',['Higher LEAP share']),(345,'Service scope',['Full-process expands services']),(450,'Operating leverage',['Volumes spread fixed costs'])]:
        right+=text(1170,y,title,30,NAVY,600)+lines(1170,y+37,detail,24)
    body+=group(right,3)
    return svg(banner(body,'Annual mix and gross margin use matching periods and the same model basis'),'Annual ATM revenue mix and gross margin, 2024 to 2028E')


def cash_chart():
    years=[year+'E' if year=='2026' else year for year in gov_val.YEARS10[5:]]
    fcf=gov_val.FCF[5:];div=gov_val.DIV_PAID[5:]
    x0,x1,yt,yb=100,1090,60,460
    sy=lambda v:yb-(v+200)/400*(yb-yt)
    body=text(45,23,'Cash flow and dividends (NT$bn)',26,NAVY,600)
    for v in [-200,-100,0,100,200]:
        y=sy(v);body+=line(x0,y,x1,y,NAVY if v==0 else 'var(--grid)',2 if v==0 else 1)+text(x0-16,y+8,str(v),22,anchor='end')
    xs=[170,365,560,755,950]
    for i,(x,yr,free,paid) in enumerate(zip(xs,years,fcf,div)):
        y=sy(free);zero=sy(0)
        if yr=='2026E' and hasattr(gov_val,'FCF26_ACT'):
            actual_y=sy(gov_val.FCF26_ACT)
            part=rect(x-53,zero,70,actual_y-zero,TEAL,3)
            part+='<g style="opacity:.4">'+rect(x-53,actual_y,70,y-actual_y,TEAL,3)+'</g>'
        else:
            part=rect(x-53,min(y,zero),70,max(1,abs(zero-y)),TEAL,3)
        part+=text(x-18,y-15 if free>=0 else y+30,f'{free:.1f}',27,TEAL,700,'middle')
        body+=group(part,1)
        yp=sy(paid);body+=group(rect(x+25,yp,40,zero-yp,NAVY,3)+text(x+45,yp-17,f'{paid:.1f}',24,NAVY,600,'middle'),2)
        body+=text(x,500,yr,26,anchor='middle')
    body+=line(460,50,460,468,'var(--grid)',1.5,'6 6')
    right=text(1170,100,f"NT${MODEL['capex'][3]/1000:,.0f}bn",48,NAVY,700)+text(1170,142,'2027E capital expenditure',25)
    right+=text(1170,249,'FCF definition',30,TEAL,600)+lines(1170,292,['Operating cash flow plus','all investing cash flow'],25)
    right+=text(1170,407,f'NT${fcf[-1]:.1f}bn',43,TEAL,700)+lines(1170,449,['2028E FCF turns positive,','but remains below dividends'],25)
    body+=group(line(1125,45,1125,493)+right,3)
    return svg(banner(body,'The investment cycle absorbs cash even as operating profitability improves'),'Free cash flow and dividends, using the same definition and values as chapter 06')


def build_sections(chart_slide, divider, wafers):
    """Return (company, economics, duration). duration is a dict of slides shown in section 04
    (build_deck.py places them): "full" 4-1 Full-process growth; "os" A-1 and "mix" A-2 in the appendix."""
    company=[divider('02','Company overview','ASE earns its profit in ATM',
                     'Packaging and testing connect chip manufacturing to the finished system.', '',
                     'This chapter covers the value chain, group structure, portfolio and end markets. Revenue mix is consolidated; application mix is within ATM.')]
    economics=[divider('03','Key point 1 · Economics','Service mix lifts profitability',
                       'Customers pay ASE for expertise and capacity, and its margins lead peers.', '',
                       'This chapter is qualitative and historical: the business model, revenue drivers and realized margins against peers. Model forecasts are in section 04. Forward figures shared with later chapters use the repository model constants.')]
    entries=[
      ('2-1 Value chain','Company overview','ASE connects chip manufacturing to system integration','The semiconductor value chain',chain_chart(),'','Source: company business overview; DIGITIMES, 29 Jul 2026.',1,''),
      ('2-2 Group structure','Company overview','ATM generates most of ASE’s gross profit','FY2021–25 and 9M26 consolidated mix; gross profit mix is estimated',structure_chart(),swatches([('ATM',BLUE),('EMS',NAVY),('Others',GRAY)]),'Source: ASEH full-year and 3Q26 earnings releases. Gross profit allocation is estimated, not a disclosed segment split.',2,'Mix percentages are rounded and may not sum to exactly 100%. 3Q26 gross margins and 9M26 mix refer to different periods.'),
      ('2-3 Portfolio','Company overview','ATM combines LEAP with mainstream packaging and testing','Portfolio classification; 3Q26 shares are model estimates',portfolio_chart(),'','Source: 3711_Model_Final_latest_line.xlsx, Sales-buildup BR7:BR8 and CQ7:CS8; supplied technology classification.',3,''),
      ('2-4 End markets','Company overview','Computing reaches 34% of ATM revenue in 3Q26','Company-reported ATM application mix, 1Q25–3Q26',applications_chart(),swatches([('Communications',GRAY),('Computing',TEAL),('Auto, consumer & others','#739bc4')]),'Source: ASEH 3Q26 earnings presentation, ATM Revenue by Application; source chart supplied in the PPTX.',4,''),
      ('3-1 Business model','Key point 1 · Economics','Customers outsource expertise and capacity to ASE','Business model and customer value',business_chart(),'','Source: ASE Technology Holding FY2025 Form 20-F, Item 4.',5,''),
      ('3-2 Revenue drivers','Key point 1 · Economics','Volume, pricing and service mix determine revenue','Packaging and testing have different billable units',drivers_chart(),'','Source: supplied economics framework; company business model disclosures.',6,''),
      ('A-1 oS growth','Appendix','oS volume more than doubles in 2027E','Shared team model, 2025 modeled allocation and 2026–28E estimates',os_chart(wafers),swatches([('oS revenue',BLUE),('YoY growth',ORANGE)]),'Source: 3711_Model_Final_latest_line.xlsx, Sales-buildup rows 10, 66 and 97; same revenue series as 3-6.',7,''),
      ('4-2 Full-process customers','Investment thesis 2 · LEAP sustainability','Full-process brings customers beyond TSMC, led by server CPUs','ASE’s 2027E full-process wafers by customer (258k) · research assumption, not confirmed orders',full_chart(),swatches([('Server CPU',TEAL),('Other customers','var(--muted)')]),'Source: supplied broker-based customer assumptions for ASE (258k wafers, matching the team model’s ASE 2027E full-process volume), not confirmed orders.',8,''),
      ('3-3 Peer margins','Key point 1 · Economics','ASE ATM gross margin reaches 30.6% in 3Q26','FY2021–25 annual results and 2026 single-quarter results shown separately',margins_chart(),swatches([(r['name'],r['color']) for r in SOURCE['peer_margin']]),'Source: ASEH, Amkor, PTI and JCET reported results and supplied research. ASE uses ATM segment margins; peers are consolidated.',9,''),
      ('A-2 Mix and margins','Appendix',f"LEAP mix rises to {MODEL['leap_mix'][-1]*100:.1f}% of ATM revenue in 2028E",'2024–25 model historical values; 2026–28E estimates',mix_chart(),swatches([('Non-LEAP',GRAY),('LEAP',TEAL),('ATM GM',ORANGE)]),'Source: 3711_Model_Final_latest_line.xlsx, Sales-buildup CQ:CU. LEAP mix = row 8 / (7 + 8); ATM GM = row 110 / (7 + 8).',10,''),
      ('3-4 Cash generation','Key point 1 · Economics','Expansion keeps free cash flow negative through 2027E','2024–25 actuals; 2026E includes a 4Q estimate; 2027–28E forecasts',cash_chart(),swatches([('Free cash flow',TEAL),('Cash dividends paid',NAVY)]),'Source: shared team model, Model (C) rows 163 + 171, 173 and 176. Light teal = 4Q26 estimate; 1–3Q26 FCF is actual. Definition and values match 6-2.',11,'The supplied forward NI and OCF series are not mixed with a different GitHub model version. FCF is replaced by gov_val.FCF, dividends by gov_val.DIV_PAID. FCF here equals operating plus all investing cash flow, not OCF minus capex and not FCFF. The original D&A and working-capital amounts are not retained as current forecasts. 2027E capex of NT$400bn is supported by the existing DCF notes. Original source notes above are retained for provenance; these overrides govern this merged slide.'),
    ]
    duration={}
    for title_attr,kicker,title,caption,figure,legend,source,number,extra in entries:
        slide=chart_slide(title_attr,kicker,title,caption,figure,legend,source,note(number,extra))
        slide=slide.replace('class="slide s-chart s-full"','class="slide s-chart s-full ce-slide"')
        if number<=4:
            company.append(slide)
        elif number in (7,8,10):       # Full-process growth: section 04; oS growth, Mix and margins: appendix
            duration[{7:'os',8:'full',10:'mix'}[number]]=slide
        elif number==11:               # 3-4 Cash generation: removed from the deck (12/06); FCF is shown in 6-2
            continue
        else:
            economics.append(slide)
    clean = lambda slides: '\n'.join(row.rstrip() for row in '\n'.join(slides).splitlines())
    return clean(company), clean(economics), {k:clean([v]) for k,v in duration.items()}


EXTRA_CSS = '''
.ce-slide .action{max-width:none;font-size:46px;margin-bottom:26px}
.ce-slide .figrow{min-height:38px;flex-wrap:wrap;gap:8px 26px}
.ce-slide .figcap{margin-bottom:0}
.ce-slide .fig svg.ce-svg{width:100%;height:auto;max-height:660px;margin-top:16px}
.ce-slide .src{line-height:1.45}
'''
