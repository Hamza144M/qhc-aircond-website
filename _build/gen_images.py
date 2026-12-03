"""Generate illustrated SVG placeholder images for the QHC site."""
import os, random

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "img")
os.makedirs(OUT, exist_ok=True)

NAVY = "#0B2A4A"; NAVY2 = "#071D35"; SKY = "#1EA7E1"; AMBER = "#FFB400"

def save(name, w, h, body, defs=""):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
           f'preserveAspectRatio="xMidYMid slice"><defs>{defs}</defs>{body}</svg>')
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg)

def skyline(x0, x1, base, rnd, fill, lit, towers=False):
    s = ""
    x = x0
    while x < x1:
        w = rnd.randint(40, 90); h = rnd.randint(80, 260)
        s += f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{fill}"/>'
        for wy in range(base - h + 14, base - 10, 22):
            for wx in range(x + 8, x + w - 10, 16):
                if rnd.random() < 0.35:
                    s += f'<rect x="{wx}" y="{wy}" width="7" height="10" fill="{lit}" opacity="{rnd.choice([.5,.7,.9])}"/>'
        x += w + rnd.randint(4, 14)
    if towers:
        cx = (x0 + x1) // 2
        for dx in (-46, 46):
            tx = cx + dx
            s += (f'<path d="M{tx-26} {base} L{tx-26} {base-360} L{tx-18} {base-380} L{tx-12} {base-420} '
                  f'L{tx-6} {base-450} L{tx} {base-520} L{tx+6} {base-450} L{tx+12} {base-420} L{tx+18} {base-380} '
                  f'L{tx+26} {base-360} L{tx+26} {base} Z" fill="{fill}"/>')
            for wy in range(base - 350, base - 10, 18):
                s += f'<rect x="{tx-18}" y="{wy}" width="36" height="3" fill="{lit}" opacity=".35"/>'
        s += f'<rect x="{cx-22}" y="{base-250}" width="44" height="10" fill="{fill}"/>'
    return s

def split_unit(x, y, w, h, louver=True):
    s = (f'<rect x="{x+6}" y="{y+10}" width="{w}" height="{h}" rx="{h*.22}" fill="#000" opacity=".25"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h*.22}" fill="url(#unit)"/>'
         f'<rect x="{x}" y="{y+h*.66}" width="{w}" height="{h*.34}" rx="{h*.12}" fill="#D7E1EA"/>'
         f'<rect x="{x+w*.06}" y="{y+h*.74}" width="{w*.88}" height="{h*.08}" rx="{h*.04}" fill="#9FB1C2"/>'
         f'<circle cx="{x+w*.9}" cy="{y+h*.3}" r="{h*.05}" fill="{SKY}"/>'
         f'<rect x="{x+w*.06}" y="{y+h*.2}" width="{w*.22}" height="{h*.06}" rx="3" fill="#C4D1DD"/>')
    return s

def airflow(x, y, w, n=5, color=SKY):
    s = ""
    for i in range(n):
        yy = y + i * 26
        s += (f'<path d="M{x+i*10} {yy} C {x+w*.3} {yy+40}, {x+w*.55} {yy-20}, {x+w} {yy+50+i*18}" '
              f'fill="none" stroke="{color}" stroke-width="{4-i*.4}" stroke-linecap="round" opacity="{.75-i*.1}" '
              f'stroke-dasharray="{60+i*8} {22+i*6}"/>')
    return s

def technician(x, y, s=1.0, facing=1):
    # simple geometric figure standing on ladder, arm raised to the right (facing=1)
    f = facing
    g = f'<g transform="translate({x} {y}) scale({s*f} {s})">'
    g += '<rect x="-34" y="150" width="26" height="120" rx="10" fill="#0E2F52"/>'
    g += '<rect x="2" y="150" width="26" height="120" rx="10" fill="#0B2742"/>'
    g += '<rect x="-38" y="262" width="34" height="16" rx="6" fill="#111"/><rect x="0" y="262" width="34" height="16" rx="6" fill="#111"/>'
    g += f'<path d="M-46 40 Q-48 20 -26 14 L26 14 Q48 20 46 40 L42 160 L-42 160 Z" fill="{NAVY}"/>'
    g += f'<rect x="-46" y="92" width="92" height="10" fill="{AMBER}"/>'
    g += f'<rect x="-42" y="150" width="84" height="14" rx="4" fill="#3a2a10"/><rect x="-6" y="150" width="12" height="14" fill="{AMBER}"/>'
    g += f'<path d="M30 30 Q70 0 96 -46" stroke="{NAVY}" stroke-width="26" stroke-linecap="round" fill="none"/>'
    g += '<circle cx="100" cy="-54" r="14" fill="#C68B5E"/>'
    g += f'<rect x="92" y="-96" width="12" height="40" rx="4" fill="{AMBER}"/><rect x="90" y="-104" width="16" height="12" rx="3" fill="#555"/>'
    g += f'<path d="M-30 30 Q-56 80 -36 120" stroke="{NAVY}" stroke-width="24" stroke-linecap="round" fill="none"/>'
    g += '<circle cx="-34" cy="124" r="13" fill="#C68B5E"/>'
    g += '<rect x="-10" y="-4" width="20" height="20" fill="#B67D52"/>'
    g += '<circle cx="0" cy="-26" r="30" fill="#C68B5E"/>'
    g += f'<path d="M-32 -30 Q-30 -64 0 -64 Q30 -64 32 -30 Z" fill="{SKY}"/><rect x="-6" y="-34" width="52" height="9" rx="4" fill="{SKY}"/>'
    g += '<circle cx="12" cy="-22" r="3" fill="#2a1a10"/>'
    g += '</g>'
    return g

def ladder(x, y, h):
    s = f'<g opacity=".95"><rect x="{x}" y="{y}" width="12" height="{h}" rx="4" fill="#B8C4CF" transform="rotate(-6 {x} {y+h})"/>'
    s += f'<rect x="{x+110}" y="{y}" width="12" height="{h}" rx="4" fill="#9DAAB6" transform="rotate(6 {x+122} {y+h})"/>'
    for i in range(1, 6):
        yy = y + i * h / 6
        s += f'<rect x="{x+4}" y="{yy}" width="114" height="9" rx="3" fill="#A9B6C2"/>'
    return s + '</g>'

UNIT_GRAD = ('<linearGradient id="unit" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E4ECF3"/></linearGradient>')

# ---------------- hero ----------------
def hero():
    rnd = random.Random(7)
    W, H = 1600, 1000
    defs = UNIT_GRAD + (
        '<linearGradient id="wall" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#123B63"/><stop offset="1" stop-color="#0A2643"/></linearGradient>'
        '<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B3E74"/><stop offset=".55" stop-color="#3C5E9C"/><stop offset="1" stop-color="#F2A65A"/></linearGradient>'
        '<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#63C8F2" stop-opacity=".55"/><stop offset="1" stop-color="#63C8F2" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0D2E50"/><stop offset="1" stop-color="#061629"/></linearGradient>')
    b = f'<rect width="{W}" height="{H}" fill="url(#wall)"/>'
    # window
    b += '<rect x="560" y="170" width="430" height="560" rx="14" fill="#0A2240"/>'
    b += '<rect x="575" y="185" width="400" height="530" rx="8" fill="url(#dusk)"/>'
    b += '<clipPath id="win"><rect x="575" y="185" width="400" height="530" rx="8"/></clipPath>'
    b += f'<g clip-path="url(#win)">{skyline(560, 1000, 715, rnd, "#13284A", "#FFD27A", towers=True)}</g>'
    b += '<rect x="770" y="185" width="10" height="530" fill="#0A2240"/><rect x="575" y="440" width="400" height="10" fill="#0A2240"/>'
    b += '<rect x="545" y="728" width="460" height="22" rx="6" fill="#0E3257"/>'
    # aircond unit with glow and airflow
    b += '<ellipse cx="1290" cy="330" rx="330" ry="200" fill="url(#glow)"/>'
    b += split_unit(1080, 230, 420, 120)
    b += airflow(1110, 380, 320, 5)
    # trunking pipe
    b += '<rect x="1480" y="290" width="26" height="560" rx="6" fill="#DCE5EE" opacity=".9"/>'
    # ladder + technician
    b += ladder(1150, 520, 400)
    b += technician(1215, 520, 1.15, facing=1)
    # floor
    b += f'<rect y="900" width="{W}" height="100" fill="url(#floor)"/>'
    b += '<ellipse cx="1220" cy="925" rx="190" ry="16" fill="#000" opacity=".35"/>'
    # toolbox
    b += f'<rect x="1380" y="850" width="150" height="70" rx="10" fill="{AMBER}"/><rect x="1380" y="870" width="150" height="8" fill="#D99400"/>'
    b += '<path d="M1425 850 v-18 h60 v18" fill="none" stroke="#333" stroke-width="8" stroke-linecap="round"/>'
    # plant
    b += '<rect x="420" y="820" width="70" height="90" rx="10" fill="#E5ECF3"/>'
    for a, c in ((-30, "#1E7F5C"), (0, "#27A06F"), (28, "#1E7F5C"), (-12, "#2BB57C"), (14, "#23956A")):
        b += f'<ellipse cx="455" cy="760" rx="22" ry="70" fill="{c}" transform="rotate({a} 455 830)"/>'
    save("hero.svg", W, H, b, defs)

# ---------------- coil before / after ----------------
def coil(name, dirty):
    rnd = random.Random(3)
    W, H = 1200, 900
    defs = UNIT_GRAD + (
        '<linearGradient id="fin" x1="0" y1="0" x2="1" y2="0">'
        + ('<stop offset="0" stop-color="#6E6150"/><stop offset=".5" stop-color="#8C7A60"/><stop offset="1" stop-color="#5D5244"/>' if dirty
           else '<stop offset="0" stop-color="#B9D7EA"/><stop offset=".5" stop-color="#F2FAFF"/><stop offset="1" stop-color="#A9CBE2"/>')
        + '</linearGradient>')
    bg = "#1A2A3A" if dirty else "#0E3358"
    b = f'<rect width="{W}" height="{H}" fill="{bg}"/>'
    # wall tiles
    for yy in range(0, H, 120):
        b += f'<rect x="0" y="{yy}" width="{W}" height="2" fill="#fff" opacity=".04"/>'
    # unit body opened
    b += '<rect x="90" y="190" width="1020" height="520" rx="60" fill="url(#unit)"/>'
    b += '<rect x="140" y="250" width="920" height="330" rx="18" fill="#2B3440"/>'
    b += '<clipPath id="c"><rect x="150" y="260" width="900" height="310" rx="12"/></clipPath><g clip-path="url(#c)">'
    b += '<rect x="150" y="260" width="900" height="310" fill="url(#fin)"/>'
    for x in range(150, 1050, 9):
        b += f'<rect x="{x}" y="260" width="3" height="310" fill="{"#4A4034" if dirty else "#8FB6D0"}" opacity=".7"/>'
    if dirty:
        for _ in range(70):
            cx, cy = rnd.randint(150, 1050), rnd.randint(260, 570)
            r = rnd.randint(10, 46)
            b += f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.7:.0f}" fill="{rnd.choice(["#3B3226","#4A3F2E","#2E2A22","#5C6B3A"])}" opacity="{rnd.choice([.5,.65,.8])}"/>'
        for _ in range(160):
            b += f'<circle cx="{rnd.randint(150,1050)}" cy="{rnd.randint(260,570)}" r="{rnd.randint(2,5)}" fill="#1F2A18" opacity=".7"/>'
    else:
        for _ in range(14):
            cx, cy = rnd.randint(180, 1020), rnd.randint(280, 550)
            b += (f'<path d="M{cx} {cy-16} L{cx+4} {cy-4} L{cx+16} {cy} L{cx+4} {cy+4} L{cx} {cy+16} L{cx-4} {cy+4} '
                  f'L{cx-16} {cy} L{cx-4} {cy-4} Z" fill="#fff" opacity=".9"/>')
    b += '</g>'
    # drip tray / louvre
    b += f'<rect x="140" y="610" width="920" height="50" rx="14" fill="{"#8E8A80" if dirty else "#D7E1EA"}"/>'
    if dirty:
        for x in (300, 520, 760, 930):
            b += f'<path d="M{x} 660 q8 30 0 50 q-8 -20 0 -50" fill="#3B3226" opacity=".7"/>'
    else:
        b += airflow(300, 700, 600, 4, "#63C8F2")
    save(name, W, H, b, defs)

# ---------------- generic scenes ----------------
def installation():
    W, H = 1200, 900
    b = '<rect width="1200" height="900" fill="#E9EFF5"/><rect y="700" width="1200" height="200" fill="#C9D4DF"/>'
    b += '<rect x="0" y="0" width="1200" height="40" fill="#D5DFE9"/>'
    b += split_unit(160, 180, 560, 160)
    b += '<path d="M700 300 H860 V700" fill="none" stroke="#FFFFFF" stroke-width="44" stroke-linejoin="round"/>'
    b += '<path d="M700 300 H860 V700" fill="none" stroke="#D3DCE5" stroke-width="44" stroke-linejoin="round" stroke-dasharray="2 70"/>'
    b += '<rect x="780" y="520" width="340" height="250" rx="14" fill="#F7FAFC" stroke="#C3CFDB" stroke-width="4"/>'
    b += '<circle cx="900" cy="645" r="90" fill="#DDE6EE"/><circle cx="900" cy="645" r="70" fill="#2B3440"/>'
    for a in range(0, 360, 60):
        b += f'<ellipse cx="900" cy="605" rx="16" ry="40" fill="#5B6B7C" transform="rotate({a} 900 645)"/>'
    b += '<circle cx="900" cy="645" r="12" fill="#DDE6EE"/>'
    for x in range(1010, 1100, 14):
        b += f'<rect x="{x}" y="560" width="6" height="170" rx="3" fill="#C3CFDB"/>'
    b += f'<path d="M760 780 H1140 M800 780 V720 M1100 780 V720" stroke="{NAVY}" stroke-width="12" stroke-linecap="round"/>'
    b += airflow(220, 380, 400, 4)
    save("installation.svg", W, H, b, UNIT_GRAD)

def electrical():
    W, H = 1200, 900
    b = f'<rect width="1200" height="900" fill="#13283F"/>'
    b += '<rect x="260" y="120" width="680" height="660" rx="24" fill="#E9EEF3"/><rect x="290" y="150" width="620" height="600" rx="14" fill="#CCD6E0"/>'
    for row, y in enumerate((210, 400, 590)):
        b += f'<rect x="320" y="{y-20}" width="560" height="14" rx="4" fill="#9AA8B6"/>'
        for i in range(8):
            x = 330 + i * 68
            on = (i + row) % 3 != 0
            b += f'<rect x="{x}" y="{y}" width="56" height="120" rx="8" fill="#FAFCFE" stroke="#AAB7C4" stroke-width="3"/>'
            b += f'<rect x="{x+18}" y="{y+(24 if on else 58)}" width="20" height="38" rx="5" fill="{SKY if on else "#5B6B7C"}"/>'
            b += f'<rect x="{x+10}" y="{y+96}" width="36" height="10" rx="3" fill="{AMBER if i==0 else "#DCE3EA"}"/>'
    b += f'<path d="M980 100 l-60 170 h50 l-40 160 l120 -210 h-55 l45 -120 Z" fill="{AMBER}"/>'
    for i, c in enumerate(("#D64545", "#1E1E1E", "#2E7D32", "#1565C0")):
        b += f'<path d="M{380+i*120} 780 C {380+i*120} 840, {420+i*110} 860, {440+i*100} 900" stroke="{c}" stroke-width="18" fill="none" stroke-linecap="round"/>'
    save("electrical.svg", W, H, b)

def completed():
    W, H = 1200, 900
    b = '<rect width="1200" height="900" fill="#F3EEE6"/><rect y="640" width="1200" height="260" fill="#C7A983"/>'
    for x in range(0, 1200, 120):
        b += f'<rect x="{x}" y="640" width="2" height="260" fill="#A88A64" opacity=".5"/>'
    b += split_unit(380, 120, 480, 136)
    b += airflow(420, 290, 380, 4)
    b += '<rect x="80" y="420" width="260" height="220" rx="8" fill="#2F6E8F"/><rect x="96" y="436" width="228" height="188" fill="#8EC5DE"/>'
    b += f'<rect x="300" y="500" width="600" height="160" rx="40" fill="{NAVY}"/><rect x="330" y="460" width="540" height="110" rx="30" fill="#164270"/>'
    b += f'<rect x="360" y="490" width="120" height="70" rx="18" fill="{AMBER}"/><rect x="720" y="490" width="120" height="70" rx="18" fill="{SKY}"/>'
    b += '<rect x="330" y="660" width="20" height="40" fill="#3A2A1A"/><rect x="850" y="660" width="20" height="40" fill="#3A2A1A"/>'
    b += '<rect x="960" y="540" width="140" height="160" rx="14" fill="#E2D6C4"/>'
    for a, c in ((-28, "#2E8B57"), (0, "#3CB371"), (26, "#2E8B57")):
        b += f'<ellipse cx="1030" cy="460" rx="28" ry="90" fill="{c}" transform="rotate({a} 1030 540)"/>'
    save("completed.svg", W, H, b, UNIT_GRAD)

def commercial():
    W, H = 1200, 900
    b = '<rect width="1200" height="900" fill="#E7EDF3"/><rect width="1200" height="260" fill="#F6F9FB"/>'
    for x in range(0, 1200, 150):
        b += f'<rect x="{x}" y="0" width="2" height="260" fill="#D5DFE8"/>'
    b += '<rect y="258" width="1200" height="4" fill="#C9D4DF"/>'
    for cx in (330, 870):
        b += f'<rect x="{cx-150}" y="200" width="300" height="80" rx="10" fill="#FFFFFF" stroke="#C3CFDB" stroke-width="4"/>'
        b += f'<rect x="{cx-90}" y="222" width="180" height="36" rx="6" fill="#D9E3EC"/>'
        for i in range(-2, 3):
            b += f'<rect x="{cx-140+ (i+2)*0}" y="{230}" width="0" height="0"/>'
        b += airflow(cx-140, 300, 280, 3)
    for i, x in enumerate(range(120, 1100, 260)):
        b += f'<rect x="{x}" y="620" width="200" height="16" rx="6" fill="{NAVY}"/><rect x="{x+20}" y="636" width="10" height="120" fill="{NAVY}"/><rect x="{x+170}" y="636" width="10" height="120" fill="{NAVY}"/>'
        b += f'<rect x="{x+60}" y="560" width="90" height="60" rx="6" fill="#2B3440"/><rect x="{x+66}" y="566" width="78" height="46" fill="{SKY if i%2 else "#63C8F2"}"/>'
    save("commercial.svg", W, H, b, UNIT_GRAD)

def outdoor():
    rnd = random.Random(11)
    W, H = 1200, 900
    b = '<rect width="1200" height="900" fill="#7FB8DD"/><rect width="1200" height="420" fill="#A9D4EE"/>'
    b += skyline(0, 1200, 520, rnd, "#5F8DB0", "#CFE6F5")
    b += '<rect y="520" width="1200" height="380" fill="#9AA6B2"/><rect y="520" width="1200" height="20" fill="#B7C1CB"/>'
    for i, x in enumerate((90, 470, 850)):
        b += f'<rect x="{x}" y="580" width="280" height="220" rx="14" fill="#F7FAFC" stroke="#AEBBC8" stroke-width="4"/>'
        b += f'<circle cx="{x+120}" cy="690" r="78" fill="#2B3440"/>'
        for a in range(0, 360, 72):
            b += f'<ellipse cx="{x+120}" cy="652" rx="14" ry="36" fill="#5B6B7C" transform="rotate({a+i*20} {x+120} 690)"/>'
        for gx in range(x + 220, x + 268, 12):
            b += f'<rect x="{gx}" y="610" width="5" height="160" rx="2" fill="#C3CFDB"/>'
        b += f'<rect x="{x+10}" y="800" width="260" height="14" fill="{NAVY}"/>'
    save("outdoor.svg", W, H, b)

def lighting():
    W, H = 1200, 900
    b = f'<rect width="1200" height="900" fill="{NAVY2}"/><rect width="1200" height="200" fill="#0F2E50"/>'
    for i, cx in enumerate((200, 600, 1000)):
        b += f'<path d="M{cx-60} 210 L{cx-280} 900 L{cx+280} 900 L{cx+60} 210 Z" fill="#FFE7A3" opacity=".12"/>'
        b += f'<rect x="{cx-70}" y="190" width="140" height="24" rx="12" fill="#F4F7FA"/><ellipse cx="{cx}" cy="214" rx="56" ry="8" fill="#FFF3C9"/>'
    b += '<rect x="520" y="560" width="160" height="220" rx="18" fill="#F4F7FA"/><rect x="560" y="610" width="80" height="120" rx="12" fill="#DDE5EC"/><rect x="588" y="630" width="24" height="44" rx="6" fill="#1EA7E1"/>'
    save("lighting.svg", W, H, b)

def og():
    W, H = 1200, 630
    b = f'<rect width="1200" height="630" fill="{NAVY}"/><circle cx="1050" cy="120" r="300" fill="{SKY}" opacity=".18"/>'
    b += split_unit(620, 200, 470, 130) + airflow(650, 360, 380, 4)
    b += '<text x="70" y="250" font-family="Arial,Helvetica,sans-serif" font-weight="800" font-size="84" fill="#fff">QHC</text>'
    b += '<text x="70" y="320" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="36" fill="#fff">Aircond &amp; Electrical</text>'
    b += f'<text x="70" y="372" font-family="Arial,Helvetica,sans-serif" font-size="28" fill="{SKY}">Kuala Lumpur &amp; Selangor</text>'
    b += f'<rect x="70" y="420" width="380" height="64" rx="14" fill="{AMBER}"/><text x="96" y="462" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="26" fill="{NAVY}">WhatsApp +60 11-2119 4462</text>'
    save("og-image.svg", W, H, b, UNIT_GRAD)

hero(); coil("before-wash.svg", True); coil("after-wash.svg", False)
installation(); electrical(); completed(); commercial(); outdoor(); lighting(); og()
print(sorted(os.listdir(OUT)))
