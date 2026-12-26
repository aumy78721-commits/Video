import math
W,H=850,1100
S='fill="#fff" stroke="#000" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
def frame(body,name,country,fact):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="8.5in" height="11in">
<rect width="{W}" height="{H}" fill="#fff"/>
<rect x="45" y="45" width="760" height="900" rx="24" fill="none" stroke="#000" stroke-width="6"/>
<g {S}>{body}</g>
<text x="425" y="1005" text-anchor="middle" font-family="Georgia,serif" font-size="40" font-weight="bold">{name}</text>
<text x="425" y="1045" text-anchor="middle" font-family="Georgia,serif" font-size="26">{country}</text>
<text x="425" y="1078" text-anchor="middle" font-family="Georgia,serif" font-size="20" font-style="italic">{fact}</text>
</svg>'''
def cloud(x,y,s=1):
    return f'<path transform="translate({x},{y}) scale({s})" d="M0 40 q-5-35 30-35 q15-30 50-10 q35-10 40 25 q25 5 15 30 z"/>'
def sun(x,y,r=45,rays=12):
    o=f'<circle cx="{x}" cy="{y}" r="{r}"/>'
    for i in range(rays):
        a=2*math.pi*i/rays
        o+=f'<line x1="{x+(r+14)*math.cos(a)}" y1="{y+(r+14)*math.sin(a)}" x2="{x+(r+42)*math.cos(a)}" y2="{y+(r+42)*math.sin(a)}"/>'
    return o
def star(x,y,r=10):
    return f'<path d="M{x} {y-r} L{x+r*.3} {y-r*.3} L{x+r} {y} L{x+r*.3} {y+r*.3} L{x} {y+r} L{x-r*.3} {y+r*.3} L{x-r} {y} L{x-r*.3} {y-r*.3} Z"/>'

# ---- Eiffel
e=cloud(90,110,1.1)+cloud(610,150,1.0)+sun(700,260,0)[:0]
e+=f'<path d="M80 905 Q425 860 770 905" />'
e+='<path d="M60 900 L790 900"/>'
# legs
e+='<path d="M300 880 Q380 640 408 420 L442 420 Q470 640 550 880 L505 880 Q455 760 425 700 Q395 760 345 880 Z"/>'
e+='<path d="M345 880 Q425 770 505 880"/>'
e+='<path d="M215 880 Q310 700 372 520 L395 520 Q340 700 300 880 Z"/>'
e+='<path d="M635 880 Q540 700 478 520 L455 520 Q510 700 550 880 Z"/>'
e+='<path d="M180 880 L300 880 L300 850 L180 850 Z"/><path d="M550 880 L670 880 L670 850 L550 850 Z"/>'
e+='<path d="M215 880 L215 850 L300 850"/>'
# platforms
e+='<rect x="330" y="505" width="190" height="26" rx="6"/>'
e+='<rect x="365" y="405" width="120" height="22" rx="6"/>'
e+='<path d="M395 405 Q410 300 418 220 L432 220 Q440 300 455 405 Z"/>'
e+='<rect x="400" y="195" width="50" height="30" rx="6"/>'
e+='<path d="M425 195 L425 130"/><path d="M425 130 l0-0"/>'
e+=star(425,115,16)
# lattice
for y in range(540,860,60):
    e+=f'<path d="M{330+(y-540)*0.2} {y} L{520-(y-540)*0.2} {y+55}"/><path d="M{520-(y-540)*0.2} {y} L{330+(y-540)*0.2} {y+55}"/>'
e+='<circle cx="150" cy="780" r="12"/><circle cx="700" cy="780" r="12"/>'
for x in (110,170):
    e+=f'<path d="M{x} 900 L{x} 820"/><circle cx="{x}" cy="790" r="38"/>'
for x in (680,740):
    e+=f'<path d="M{x} 900 L{x} 820"/><circle cx="{x}" cy="790" r="38"/>'
open('pages/01-eiffel-tower.svg','w').write(frame(e,'Eiffel Tower','Paris, France','Built in 1889, it is 330 metres tall.'))

# ---- Taj Mahal
t=cloud(80,100,1.1)+cloud(620,130,1.0)+sun(710,300,35,10)
t+='<rect x="190" y="720" width="470" height="150" rx="6"/>'  # base platform
t+='<rect x="215" y="690" width="420" height="40"/>'
t+='<rect x="285" y="470" width="280" height="225"/>'
t+='<path d="M385 695 L385 580 Q425 530 465 580 L465 695 Z"/>'
t+='<path d="M305 695 L305 600 Q330 570 355 600 L355 695 Z"/><path d="M495 695 L495 600 Q520 570 545 600 L545 695 Z"/>'
# main dome
t+='<path d="M335 470 Q320 330 425 285 Q530 330 515 470 Z"/>'
t+='<path d="M425 285 L425 235"/><circle cx="425" cy="222" r="14"/>'
t+='<path d="M425 235 Q405 300 400 470 M425 235 Q445 300 450 470"/>'
# small domes
t+='<path d="M290 470 Q285 410 320 400 Q355 410 350 470 Z"/><path d="M500 470 Q495 410 530 400 Q565 410 560 470 Z"/>'
# side wings
t+='<rect x="190" y="580" width="95" height="115"/><rect x="565" y="580" width="95" height="115"/>'
t+='<path d="M215 695 L215 640 Q237 610 260 640 L260 695 Z"/><path d="M590 695 L590 640 Q612 610 635 640 L635 695 Z"/>'
# minarets
for x in (110,740):
    t+=f'<rect x="{x-20}" y="560" width="40" height="320"/><rect x="{x-28}" y="540" width="56" height="26" rx="5"/><rect x="{x-28}" y="640" width="56" height="20" rx="5"/>'
    t+=f'<path d="M{x-20} 540 Q{x-20} 480 {x} 470 Q{x+20} 480 {x+20} 540 Z"/><circle cx="{x}" cy="455" r="10"/>'
# pool
t+='<path d="M360 880 L490 880 L560 960 L290 960 Z"/><path d="M425 890 L425 955" /><path d="M330 920 Q380 905 425 920 Q470 935 520 920"/>'
for x in (130,720):
    t+=f'<path d="M{x} 900 Q{x-20} 860 {x} 830 Q{x+20} 860 {x} 900Z"/>'
open('pages/02-taj-mahal.svg','w').write(frame(t,'Taj Mahal','Agra, India','Made of white marble, it took about 20 years to build.'))

# ---- Pyramids
p=cloud(70,90,1.1)+cloud(560,120,1.2)+sun(150,300,48,14)
p+='<path d="M60 760 Q250 700 425 745 Q600 700 790 760 L790 900 L60 900 Z"/>'
p+='<path d="M380 760 L585 330 L790 760 Z"/><path d="M585 330 L585 760"/><path d="M485 545 L690 545 M435 650 L740 650"/>'
p+='<path d="M120 800 L330 380 L540 800 Z"/><path d="M330 380 L330 800"/>'
for y,a,b in ((460,300,360),(540,260,400),(620,225,440),(700,185,480)):
    p+=f'<path d="M{a} {y} L{b} {y}"/>'
p+='<path d="M60 900 Q250 840 425 880 Q600 840 790 900"/>'
# sphinx-ish camel simple: palm tree + camel
p+='<path d="M650 860 Q640 790 660 740 M660 740 q-50-20-70 10 M660 740 q-10-50-50-50 M660 740 q30-45 70-30 M660 740 q50 5 55 40 M660 740 q-35 5-40 40"/>'
p+='<ellipse cx="260" cy="830" rx="60" ry="26"/><ellipse cx="240" cy="805" rx="22" ry="26"/><path d="M215 830 L212 880 M245 850 L243 880 M280 850 L282 880 M305 835 L310 880"/><path d="M200 805 q-25-10-30-30 q15-5 30 8"/>'
open('pages/03-pyramids-of-giza.svg','w').write(frame(p,'Pyramids of Giza','Giza, Egypt','The Great Pyramid was the tallest structure on Earth for 3,800 years.'))
