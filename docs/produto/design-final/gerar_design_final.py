import math
W, H = 1800, 1240
o = []
a = o.append
F = "font-family='DejaVu Sans, Liberation Sans, Arial, sans-serif'"

a(f"""<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {F}>
<defs>
 <linearGradient id='ceu' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#cfe6f7'/><stop offset='1' stop-color='#f4f9fd'/></linearGradient>
 <linearGradient id='metal' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#7d868e'/><stop offset='.45' stop-color='#e3e7ea'/><stop offset='1' stop-color='#6f7880'/></linearGradient>
 <linearGradient id='metalh' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#e3e7ea'/><stop offset='1' stop-color='#78818a'/></linearGradient>
 <linearGradient id='petg' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#d9dde2'/><stop offset='.4' stop-color='#ffffff'/><stop offset='1' stop-color='#c4c9cf'/></linearGradient>
 <linearGradient id='pvc' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#a9aeb3'/><stop offset='.45' stop-color='#e9ecee'/><stop offset='1' stop-color='#9ca2a8'/></linearGradient>
 <linearGradient id='caixa' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#eef0f2'/><stop offset='1' stop-color='#c6cbd0'/></linearGradient>
 <radialGradient id='concha' cx='.35' cy='.35' r='.7'><stop offset='0' stop-color='#ffffff'/><stop offset='1' stop-color='#b9bfc6'/></radialGradient>
 <pattern id='tela' width='4' height='4' patternUnits='userSpaceOnUse'><path d='M0 0H4M0 0V4' stroke='#555' stroke-width='.6'/></pattern>
 <pattern id='solo' width='14' height='14' patternUnits='userSpaceOnUse'><rect width='14' height='14' fill='#b79c74'/><circle cx='4' cy='5' r='1.3' fill='#9c8360'/><circle cx='10' cy='11' r='1' fill='#9c8360'/></pattern>
 <marker id='seta' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill='#33506b'/></marker>
</defs>
<rect width='{W}' height='{H}' fill='#ffffff'/>
<rect x='0' y='0' width='1120' height='1040' fill='url(#ceu)'/>
<rect x='0' y='1040' width='1120' height='34' fill='#7fae5a'/>
<rect x='0' y='1060' width='1120' height='30' fill='url(#solo)'/>
""")

# ---------- título ----------
a("<text x='30' y='48' font-size='30' font-weight='bold' fill='#1d3557'>Estação de Qualidade do Ar e Clima: possível design final</text>")
a("<text x='30' y='78' font-size='16' fill='#4a5a6a'>Desenho conceitual, fora de escala. Medidas definitivas depois da P1 (medidas reais) e do desenho 3D (P3).</text>")

# ---------- rosa dos ventos ----------
cx, cy = 1050, 150
a(f"<g transform='translate({cx},{cy})'><circle r='34' fill='#fff' fill-opacity='.8' stroke='#33506b'/>"
  "<path d='M0 -30 L7 0 L0 30 L-7 0Z' fill='#33506b'/><path d='M0 -30 L7 0 L-7 0Z' fill='#c0392b'/>"
  "<text y='-38' font-size='14' text-anchor='middle' font-weight='bold' fill='#c0392b'>N</text></g>")
a("<text x='1050' y='210' font-size='12' text-anchor='middle' fill='#33506b'>zero do cata-vento</text>")
a("<text x='1050' y='225' font-size='12' text-anchor='middle' fill='#33506b'>ajustado no norte</text>")

# ---------- casa / parede ao fundo (lado esquerdo) ----------
a("<rect x='0' y='300' width='70' height='740' fill='#e7d8c3' stroke='#b9a68a'/>")
a("<path d='M0 300 L90 290 L90 300Z' fill='#a5523c'/>")
a("<rect x='-5' y='282' width='95' height='18' fill='#a5523c'/>")
a("<text x='35' y='700' font-size='13' fill='#7a6a52' transform='rotate(-90 35 700)' text-anchor='middle'>parede, face SUL (sombra)</text>")
# tomada e fonte
a("<rect x='60' y='880' width='26' height='34' rx='3' fill='#fff' stroke='#777'/><circle cx='73' cy='892' r='2.5' fill='#555'/><circle cx='73' cy='902' r='2.5' fill='#555'/>")
a("<rect x='86' y='884' width='34' height='26' rx='4' fill='#333'/><text x='103' y='901' font-size='10' fill='#fff' text-anchor='middle'>5V 3A</text>")

# ---------- mastro ----------
MX = 520
a(f"<rect x='{MX-11}' y='170' width='22' height='870' fill='url(#metal)' stroke='#5d666e' stroke-width='1'/>")
a(f"<rect x='{MX-14}' y='164' width='28' height='10' rx='3' fill='#6f7880'/>")
# luva/base no chão
a(f"<rect x='{MX-22}' y='1020' width='44' height='24' fill='#8e969d' stroke='#5d666e'/>")
a(f"<ellipse cx='{MX}' cy='1044' rx='45' ry='9' fill='#9a9a9a' stroke='#6a6a6a'/>")
# travessa no topo
a(f"<rect x='330' y='224' width='390' height='12' fill='url(#metalh)' stroke='#5d666e'/>")
for x in (MX-24, MX+12):
    a(f"<path d='M{x} 222 q6 -8 12 0 v16 q-6 8 -12 0z' fill='#a8b0b6' stroke='#5d666e' stroke-width='.8'/>")
# mãos-francesas
a(f"<line x1='{MX}' y1='300' x2='400' y2='236' stroke='#7d868e' stroke-width='5'/>")
a(f"<line x1='{MX}' y1='300' x2='640' y2='236' stroke='#7d868e' stroke-width='5'/>")

# ---------- anemômetro ----------
AX, AY = 345, 150
# carcaça
a(f"<rect x='{AX-17}' y='{AY+18}' width='34' height='58' rx='4' fill='url(#petg)' stroke='#8a8f98'/>")
a(f"<ellipse cx='{AX}' cy='{AY+18}' rx='17' ry='5' fill='#f6f7f8' stroke='#8a8f98'/>")
a(f"<rect x='{AX-3}' y='{AY}' width='6' height='20' fill='url(#metal)' stroke='#5d666e' stroke-width='.6'/>")
a(f"<rect x='{AX-12}' y='{AY+76}' width='24' height='10' fill='#c9ced3' stroke='#8a8f98'/>")
R = 92
cups = []
for k in range(3):
    th = math.radians(90 + 120 * k + 15)
    px, py = AX + R * math.cos(th), AY + R * 0.32 * math.sin(th)
    cups.append((py, px, th))
# braços atrás primeiro
def cup(px, py, th):
    # direção tangencial (sentido anti-horário visto de cima)
    tx, ty = -math.sin(th), math.cos(th) * 0.32
    n = math.hypot(tx, ty); tx, ty = tx / n, ty / n
    s = f"<circle cx='{px:.1f}' cy='{py:.1f}' r='21' fill='url(#concha)' stroke='#8a8f98'/>"
    ox, oy = px + tx * 9, py + ty * 9
    ang = math.degrees(math.atan2(ty, tx))
    s += f"<ellipse cx='{ox:.1f}' cy='{oy:.1f}' rx='7' ry='18' transform='rotate({ang:.1f} {ox:.1f} {oy:.1f})' fill='#9aa1a8' stroke='#7a8088'/>"
    return s
for py, px, th in sorted(cups):
    if py < AY:
        a(f"<line x1='{AX}' y1='{AY}' x2='{px:.1f}' y2='{py:.1f}' stroke='#c4c9cf' stroke-width='5' stroke-linecap='round'/>")
        a(cup(px, py, th))
a(f"<ellipse cx='{AX}' cy='{AY}' rx='16' ry='8' fill='url(#petg)' stroke='#8a8f98'/>")
a(f"<ellipse cx='{AX}' cy='{AY-4}' rx='16' ry='6' fill='#ffffff' stroke='#8a8f98'/>")
for py, px, th in sorted(cups):
    if py >= AY:
        a(f"<line x1='{AX}' y1='{AY}' x2='{px:.1f}' y2='{py:.1f}' stroke='#d4d8dc' stroke-width='5' stroke-linecap='round'/>")
        a(cup(px, py, th))
a(f"<path d='M{AX+70} {AY-48} a 80 22 0 0 1 40 22' fill='none' stroke='#33506b' stroke-width='1.6' marker-end='url(#seta)'/>")

# ---------- cata-vento ----------
VX, VY = 690, 150
a(f"<rect x='{VX-17}' y='{VY+18}' width='34' height='58' rx='4' fill='url(#petg)' stroke='#8a8f98'/>")
a(f"<ellipse cx='{VX}' cy='{VY+18}' rx='17' ry='5' fill='#f6f7f8' stroke='#8a8f98'/>")
a(f"<rect x='{VX-12}' y='{VY+76}' width='24' height='10' fill='#c9ced3' stroke='#8a8f98'/>")
a(f"<rect x='{VX-3}' y='{VY-4}' width='6' height='24' fill='url(#metal)' stroke='#5d666e' stroke-width='.6'/>")
# haste
a(f"<rect x='{VX-95}' y='{VY-6}' width='190' height='7' rx='3' fill='url(#metalh)' stroke='#5d666e' stroke-width='.8'/>")
# ponta (seta + contrapeso)
a(f"<path d='M{VX-118} {VY-3} L{VX-92} {VY-17} L{VX-92} {VY+11}Z' fill='#ffffff' stroke='#8a8f98'/>")
a(f"<circle cx='{VX-70}' cy='{VY-3}' r='10' fill='url(#concha)' stroke='#8a8f98'/>")
# aleta
a(f"<path d='M{VX+55} {VY-3} L{VX+95} {VY-52} L{VX+140} {VY-52} L{VX+140} {VY+30} L{VX+95} {VY+30}Z' fill='url(#petg)' stroke='#8a8f98'/>")
a(f"<ellipse cx='{VX}' cy='{VY-3}' rx='9' ry='5' fill='#fff' stroke='#8a8f98'/>")

# ---------- abrigo de radiação ----------
SX = 290
a(f"<rect x='{SX+20}' y='436' width='{MX-SX-20}' height='10' fill='url(#metalh)' stroke='#5d666e'/>")
a(f"<rect x='{MX-16}' y='430' width='32' height='22' rx='3' fill='#8e969d' stroke='#5d666e'/>")
a(f"<rect x='{SX-50}' y='470' width='100' height='150' fill='#55606a'/>")
for rx_ in (SX-38, SX, SX+38):
    a(f"<line x1='{rx_}' y1='450' x2='{rx_}' y2='640' stroke='#8d959c' stroke-width='3'/>")
# sensores visíveis entre os pratos
a(f"<rect x='{SX-24}' y='553' width='18' height='14' fill='#6a3d9a'/><rect x='{SX+6}' y='548' width='16' height='24' fill='#ffffff' stroke='#999'/>")
plates = list(range(472, 636, 20))
for i, y in enumerate(plates):
    a(f"<path d='M{SX-62} {y} Q{SX} {y-22} {SX+62} {y} L{SX+78} {y+10} Q{SX} {y-6} {SX-78} {y+10}Z' fill='url(#petg)' stroke='#8a8f98'/>")
    a(f"<path d='M{SX-78} {y+10} Q{SX} {y+20} {SX+78} {y+10}' fill='none' stroke='#8a8f98'/>")
# chapéu
a(f"<path d='M{SX-82} 462 Q{SX} 404 {SX+82} 462 Q{SX} 478 {SX-82} 462Z' fill='url(#petg)' stroke='#8a8f98'/>")
a(f"<rect x='{SX+12}' y='430' width='12' height='20' fill='#a8b0b6' stroke='#5d666e'/>")

# ---------- caixa IP65 ----------
BX, BY, BW, BH, DX, DY = 545, 590, 160, 130, 34, -20
a(f"<rect x='{MX-14}' y='610' width='40' height='14' fill='#8e969d' stroke='#5d666e'/><rect x='{MX-14}' y='690' width='40' height='14' fill='#8e969d' stroke='#5d666e'/>")
a(f"<polygon points='{BX},{BY} {BX+BW},{BY} {BX+BW+DX},{BY+DY} {BX+DX},{BY+DY}' fill='#f3f5f6' stroke='#7d858c'/>")
a(f"<polygon points='{BX+BW},{BY} {BX+BW+DX},{BY+DY} {BX+BW+DX},{BY+BH+DY} {BX+BW},{BY+BH}' fill='#b3b9bf' stroke='#7d858c'/>")
a(f"<rect x='{BX}' y='{BY}' width='{BW}' height='{BH}' fill='url(#caixa)' stroke='#7d858c'/>")
a(f"<rect x='{BX+6}' y='{BY+6}' width='{BW-12}' height='{BH-12}' fill='none' stroke='#9aa1a8' stroke-dasharray='0'/>")
for x, y in ((BX+12, BY+12), (BX+BW-12, BY+12), (BX+12, BY+BH-12), (BX+BW-12, BY+BH-12)):
    a(f"<circle cx='{x}' cy='{y}' r='4' fill='#d0d4d8' stroke='#7d858c'/><line x1='{x-3}' y1='{y}' x2='{x+3}' y2='{y}' stroke='#555'/>")
a(f"<text x='{BX+BW/2}' y='{BY+62}' font-size='18' font-weight='bold' text-anchor='middle' fill='#56606a'>IP65</text>")
a(f"<text x='{BX+BW/2}' y='{BY+82}' font-size='11' text-anchor='middle' fill='#56606a'>ESP32 + expansora</text>")
# prensa-cabos embaixo
glands = [BX+22, BX+50, BX+78, BX+106, BX+134]
for gx in glands:
    a(f"<rect x='{gx-7}' y='{BY+BH}' width='14' height='9' fill='#2f3438'/><rect x='{gx-5}' y='{BY+BH+9}' width='10' height='6' fill='#454b50'/>")
a(f"<circle cx='{BX+BW-6}' cy='{BY+BH-3}' r='2' fill='#333'/>")

# ---------- "U" de PVC ----------
UX, UY = 700, 840
a(f"<rect x='{MX+10}' y='{UY-34}' width='{UX-MX+20}' height='10' fill='url(#metalh)' stroke='#5d666e'/>")
a(f"<rect x='{MX-16}' y='{UY-40}' width='32' height='22' rx='3' fill='#8e969d' stroke='#5d666e'/>")
u = f"M{UX-50} {UY+100} V{UY+20} Q{UX-50} {UY-28} {UX} {UY-28} Q{UX+50} {UY-28} {UX+50} {UY+20} V{UY+100}"
a(f"<path d='{u}' fill='none' stroke='#7f868d' stroke-width='52'/>")
a(f"<path d='{u}' fill='none' stroke='#dfe3e6' stroke-width='46'/>")
a(f"<path d='{u}' fill='none' stroke='#f7f8f9' stroke-width='14' stroke-opacity='.8' transform='translate(-8,0)'/>")
for x in (UX-50, UX+50):
    a(f"<rect x='{x-26}' y='{UY+40}' width='52' height='12' fill='#c9ced2' stroke='#7f868d'/>")
    a(f"<ellipse cx='{x}' cy='{UY+100}' rx='23' ry='7' fill='url(#tela)' stroke='#7f868d'/>")
    a(f"<ellipse cx='{x}' cy='{UY+100}' rx='23' ry='7' fill='#333' fill-opacity='.35'/>")
a(f"<rect x='{UX-28}' y='{UY-56}' width='56' height='16' rx='3' fill='#c9ced2' stroke='#7f868d'/>")
a(f"<text x='{UX+82}' y='{UY+112}' font-size='12' fill='#2a7fb8'>o ar entra por baixo,</text>")
a(f"<text x='{UX+82}' y='{UY+127}' font-size='12' fill='#2a7fb8'>a chuva não</text>")

# ---------- pluviômetro ----------
PX = 960
a(f"<rect x='{PX-6}' y='890' width='12' height='150' fill='url(#metal)' stroke='#5d666e'/>")
a(f"<rect x='{PX-40}' y='884' width='80' height='8' fill='#8e969d' stroke='#5d666e'/>")
a(f"<rect x='{PX-55}' y='780' width='110' height='104' fill='url(#petg)' stroke='#8a8f98'/>")
a(f"<ellipse cx='{PX}' cy='884' rx='55' ry='10' fill='#e3e6e9' stroke='#8a8f98'/>")
a(f"<path d='M{PX-62} 760 L{PX+62} 760 L{PX+55} 790 L{PX-55} 790Z' fill='url(#petg)' stroke='#8a8f98'/>")
a(f"<ellipse cx='{PX}' cy='760' rx='62' ry='13' fill='#9aa1a8' stroke='#8a8f98'/>")
a(f"<ellipse cx='{PX}' cy='762' rx='54' ry='10' fill='url(#tela)'/>")
for i in range(3):
    a(f"<line x1='{PX-30+30*i}' y1='892' x2='{PX-30+30*i}' y2='902' stroke='#2a7fb8' stroke-width='2' stroke-dasharray='2 3'/>")
# nível de bolha
a(f"<rect x='{PX-18}' y='866' width='36' height='9' rx='4' fill='#fffbd0' stroke='#8a8f98'/><circle cx='{PX}' cy='870.5' r='3' fill='#9bd17a'/>")
# gotas de chuva
for x, y in ((925, 700), (960, 680), (995, 710), (940, 730), (985, 735)):
    a(f"<path d='M{x} {y} q4 8 0 11 q-4 -3 0 -11z' fill='#2a7fb8' fill-opacity='.7'/>")

# ---------- cabos ----------
cab = "fill='none' stroke='#26292c' stroke-width='3' stroke-linecap='round'"
# cabo manga do topo descendo o mastro
a(f"<path d='M{AX} {AY+86} C{AX} 260 {MX-16} 250 {MX-16} 300 L{MX-16} 580 C{MX-16} 760 {glands[0]} 760 {glands[0]} {BY+BH+15}' {cab}/>")
a(f"<path d='M{VX} {VY+86} C{VX} 250 {MX-16} 250 {MX-16} 300' {cab}/>")

# abrigo -> caixa
a(f"<path d='M{SX} 645 C{SX} 760 {glands[1]} 790 {glands[1]} {BY+BH+15}' {cab}/>")
# U -> caixa
a(f"<path d='M{UX} {UY-56} C{UX} {UY-110} {glands[2]} 780 {glands[2]} {BY+BH+15}' {cab}/>")
# pluviômetro -> caixa (pelo chão)
a(f"<path d='M{PX} 1000 C{PX} 1030 860 1034 760 1034 L{MX+30} 1034 C{MX+40} 1034 {MX+40} 980 {glands[3]+40} 960 C{glands[3]} 940 {glands[3]} 800 {glands[3]} {BY+BH+15}' {cab}/>")
# energia
a(f"<path d='M120 897 C200 897 300 1000 {MX-40} 1000 C{MX-30} 1000 {MX-30} 980 {MX-30} 960 C{MX-30} 860 {glands[4]} 900 {glands[4]} {BY+BH+15}' fill='none' stroke='#b03a2e' stroke-width='3.5' stroke-linecap='round'/>")

# cotas
a("<line x1='160' y1='1040' x2='160' y2='560' stroke='#33506b' stroke-width='1.4' marker-start='url(#seta)' marker-end='url(#seta)'/>")
a("<text x='150' y='800' font-size='13' fill='#33506b' transform='rotate(-90 150 800)' text-anchor='middle'>1,5 a 3 m do chão</text>")
a("<line x1='70' y1='420' x2='205' y2='420' stroke='#33506b' stroke-width='1.4' marker-start='url(#seta)' marker-end='url(#seta)'/>")
a("<text x='138' y='412' font-size='13' fill='#33506b' text-anchor='middle'>≥ 1 m da parede</text>")
a(f"<text x='{PX}' y='1000' font-size='12' text-anchor='middle' fill='#33506b' dx='0' dy='0'> </text>")
a(f"<text x='{PX+70}' y='840' font-size='12' fill='#33506b'>nivelado, longe</text>")
a(f"<text x='{PX+70}' y='855' font-size='12' fill='#33506b'>de beirais e</text>")
a(f"<text x='{PX+70}' y='870' font-size='12' fill='#33506b'>árvores</text>")
a(f"<text x='790' y='110' font-size='12' fill='#33506b'>topo do mastro: livre de obstáculos</text>")

# ---------- números (balões) ----------
def bal(n, x, y, tx, ty):
    a(f"<line x1='{x}' y1='{y}' x2='{tx}' y2='{ty}' stroke='#1d3557' stroke-width='1.3'/><circle cx='{tx}' cy='{ty}' r='3' fill='#1d3557'/>")
    a(f"<circle cx='{x}' cy='{y}' r='15' fill='#1d3557'/><text x='{x}' y='{y+5.5}' font-size='15' font-weight='bold' fill='#fff' text-anchor='middle'>{n}</text>")
bal(1, 230, 130, AX-60, AY-4)
bal(2, 830, 165, VX+120, VY-10)
bal(3, 450, 330, MX+4, 380)
bal(4, 210, 500, SX-70, 520)
bal(5, 790, 600, BX+BW+DX-4, 640)
bal(6, 820, 880, UX+70, UY+20)
bal(7, 1060, 770, PX+58, 790)
bal(8, 440, 760, MX-16, 520)
bal(9, 300, 940, 330, 980)
bal(10, 760, 735, glands[4]+7, BY+BH+5)

# ---------- legenda ----------
leg = [
 ("1", "Anemômetro de conchas impresso: 2 × 608ZZ, ímã + A3144 → GPIO27"),
 ("2", "Cata-vento (direção): AS5600 + ímã diametral → GPIO35"),
 ("3", "Mastro eletroduto 3/4\" galvanizado (1,5–2 m) + travessa"),
 ("4", "Abrigo de radiação impresso (7–8 pratos): BME280 + DHT22"),
 ("5", "Caixa IP65: ESP32 na placa expansora com bornes (detalhe A)"),
 ("6", "\"U\" de PVC 75 mm com tela: PMS7003 + MQ135, aberturas p/ baixo"),
 ("7", "Pluviômetro de báscula impresso: ímã + A3144 → GPIO26 (detalhe C)"),
 ("8", "Cabos manga 4 vias dos sensores até a caixa"),
 ("9", "Energia: fonte 5 V interna + cabo 2 × 0,75 mm² até VIN/GND"),
 ("10", "Prensa-cabos PG7/PG9 por baixo + furo de dreno de 3 mm"),
]
a("<rect x='20' y='1100' width='1100' height='128' rx='8' fill='#f4f6f8' stroke='#d0d6dc'/>")
for i, (n, t) in enumerate(leg):
    col, row = i // 5, i % 5
    x, y = 40 + col * 550, 1122 + row * 23
    a(f"<circle cx='{x}' cy='{y-5}' r='9' fill='#1d3557'/><text x='{x}' y='{y-1}' font-size='10' font-weight='bold' fill='#fff' text-anchor='middle'>{n}</text>")
    a(f"<text x='{x+16}' y='{y}' font-size='12.5' fill='#22303c'>{t}</text>")

# =================== PAINEL DIREITO: DETALHES ===================
PXL = 1145
def painel(y, h, titulo):
    a(f"<rect x='{PXL}' y='{y}' width='635' height='{h}' rx='10' fill='#f8fafb' stroke='#c9d1d8'/>")
    a(f"<text x='{PXL+18}' y='{y+28}' font-size='17' font-weight='bold' fill='#1d3557'>{titulo}</text>")
def lbl(x, y, t, tx, ty, anchor='start'):
    a(f"<line x1='{tx}' y1='{ty}' x2='{x}' y2='{y-4}' stroke='#5a6b7b' stroke-width='1'/><circle cx='{tx}' cy='{ty}' r='2.2' fill='#5a6b7b'/>")
    a(f"<text x='{x}' y='{y}' font-size='11.5' fill='#22303c' text-anchor='{anchor}'>{t}</text>")

# ----- A: dentro da caixa -----
painel(20, 440, "A · Dentro da caixa IP65 (tampa aberta)")
cx0, cy0 = 1200, 70
a(f"<rect x='{cx0}' y='{cy0}' width='300' height='330' rx='10' fill='#d5dade' stroke='#7d858c' stroke-width='2'/>")
a(f"<rect x='{cx0+12}' y='{cy0+12}' width='276' height='306' rx='6' fill='#eef1f3' stroke='#9aa1a8'/>")
# placa de montagem impressa
a(f"<rect x='{cx0+24}' y='{cy0+24}' width='252' height='282' rx='4' fill='#ffffff' stroke='#b8bec5' stroke-dasharray='5 3'/>")
# expansora
ex, ey = cx0+40, cy0+40
a(f"<rect x='{ex}' y='{ey}' width='150' height='190' rx='4' fill='#1f6f3f' stroke='#124a29'/>")
# bornes dos dois lados
for i in range(15):
    for bxp in (ex+4, ex+130):
        a(f"<rect x='{bxp}' y='{ey+8+i*12}' width='16' height='11' fill='#2c8fd6' stroke='#1b5e8c' stroke-width='.6'/><circle cx='{bxp+8}' cy='{ey+13.5+i*12}' r='3' fill='#c9ced3'/>")
# ESP32
a(f"<rect x='{ex+28}' y='{ey+14}' width='94' height='162' rx='3' fill='#1b1b1b'/>")
a(f"<rect x='{ex+40}' y='{ey+24}' width='70' height='60' rx='2' fill='#c7ccd1' stroke='#8a8f98'/>")
a(f"<text x='{ex+75}' y='{ey+58}' font-size='10' text-anchor='middle' fill='#444'>ESP32</text>")
a(f"<rect x='{ex+64}' y='{ey+168}' width='22' height='12' fill='#9aa1a8'/>")
# capacitor e plaquinha de resistores
pbx, pby = cx0+200, cy0+50
a(f"<rect x='{pbx}' y='{pby}' width='64' height='88' fill='#c9a46a' stroke='#8a6a3a'/>")
for i in range(6):
    for j in range(9):
        a(f"<circle cx='{pbx+6+i*10.5}' cy='{pby+6+j*9.6}' r='1.4' fill='#b08040'/>")
for i, yy in enumerate((pby+18, pby+36, pby+54, pby+72)):
    a(f"<rect x='{pbx+16}' y='{yy-4}' width='30' height='8' rx='3' fill='#d9c08a' stroke='#7a5a2a'/><rect x='{pbx+24}' y='{yy-4}' width='3' height='8' fill='#c0392b'/><rect x='{pbx+30}' y='{yy-4}' width='3' height='8' fill='#6a3d9a'/>")
a(f"<rect x='{pbx+8}' y='{pby+110}' width='26' height='40' rx='4' fill='#1d3a70' stroke='#0d1f40'/><rect x='{pbx+8}' y='{pby+110}' width='6' height='40' fill='#cfd6e0'/>")
# prensa-cabos inferiores e cabos
for i, gx in enumerate(range(cx0+40, cx0+300, 52)):
    a(f"<rect x='{gx-9}' y='{cy0+330}' width='18' height='14' fill='#2f3438'/>")
    a(f"<path d='M{gx} {cy0+344} V{cy0+370}' stroke='#26292c' stroke-width='4'/>")
    a(f"<path d='M{gx} {cy0+330} C{gx} {cy0+290} {ex+(4 if i<2 else 146)} {cy0+280} {ex+(12 if i<2 else 138)} {ey+150-i*20}' fill='none' stroke='{'#b03a2e' if i==4 else '#3a3f44'}' stroke-width='2'/>")
a(f"<circle cx='{cx0+285}' cy='{cy0+322}' r='3' fill='#333'/>")
lx = cx0+330
lbl(lx, 92, "placa expansora 30 pinos com bornes", ex+150, ey+30)
lbl(lx, 116, "(conferir largura entre fileiras)", ex+150, ey+30)
lbl(lx, 150, "plaquinha perfurada: pull-ups 4,7 k", pbx+64, pby+30)
lbl(lx, 168, "(DHT22, A3144) e divisor do MQ135", pbx+64, pby+30)
lbl(lx, 210, "capacitor 470 µF / 16 V no VIN", pbx+34, pby+128)
lbl(lx, 250, "jumper da fileira V em 3,3 V;", ex+138, ey+120)
lbl(lx, 268, "5 V só para PMS7003, MQ135, A3144", ex+138, ey+120)
lbl(lx, 306, "placa de montagem impressa", cx0+270, cy0+250)
lbl(lx, 324, "com insertos M3 e espaçadores", cx0+270, cy0+250)
lbl(lx, 372, "5 prensa-cabos por baixo:", cx0+248, cy0+337)
a(f"<text x='{lx}' y='390' font-size='11.5' fill='#22303c'>energia, abrigo, \"U\", mastro, chuva</text>")
lbl(lx, 420, "dreno de 3 mm no ponto mais baixo", cx0+285, cy0+322)

# ----- B: eixo do anemômetro / cata-vento -----
painel(475, 345, "B · Eixo do anemômetro e do cata-vento (corte)")
ox, oy = 1300, 530
# cubo
a(f"<path d='M{ox-55} {oy+20} Q{ox} {oy-20} {ox+55} {oy+20}Z' fill='url(#petg)' stroke='#8a8f98'/>")
a(f"<line x1='{ox-55}' y1='{oy+12}' x2='{ox-120}' y2='{oy+12}' stroke='#c4c9cf' stroke-width='6'/><circle cx='{ox-130}' cy='{oy+12}' r='16' fill='url(#concha)' stroke='#8a8f98'/>")
# carcaça (corte)
a(f"<rect x='{ox-50}' y='{oy+30}' width='100' height='210' fill='#eef0f2' stroke='#8a8f98' stroke-width='2'/>")
a(f"<rect x='{ox-50}' y='{oy+30}' width='14' height='210' fill='#dfe3e7' stroke='#8a8f98'/><rect x='{ox+36}' y='{oy+30}' width='14' height='210' fill='#dfe3e7' stroke='#8a8f98'/>")
# saia contra chuva
a(f"<path d='M{ox-50} {oy+28} L{ox-64} {oy+50} M{ox+50} {oy+28} L{ox+64} {oy+50}' stroke='#8a8f98' stroke-width='3'/>")
# eixo
a(f"<rect x='{ox-6}' y='{oy}' width='12' height='190' fill='url(#metal)' stroke='#5d666e'/>")
# rolamentos
for by_ in (oy+45, oy+120):
    a(f"<rect x='{ox-36}' y='{by_}' width='72' height='22' fill='#b0b7be' stroke='#555'/><circle cx='{ox-22}' cy='{by_+11}' r='6' fill='#e5e8eb' stroke='#555'/><circle cx='{ox+22}' cy='{by_+11}' r='6' fill='#e5e8eb' stroke='#555'/>")
# ímã
a(f"<rect x='{ox-20}' y='{oy+178}' width='40' height='14' fill='#c0392b'/><rect x='{ox}' y='{oy+178}' width='20' height='14' fill='#2a5aa8'/>")
# sensor
a(f"<rect x='{ox-14}' y='{oy+212}' width='28' height='8' fill='#1f6f3f'/><rect x='{ox-6}' y='{oy+204}' width='12' height='8' fill='#222'/>")
a(f"<path d='M{ox} {oy+220} V{oy+275}' stroke='#26292c' stroke-width='4'/>")
lx = 1430
lbl(lx, oy+12, "cubo e conchas impressos", ox+40, oy+8)
lbl(lx, oy+45, "saia: a chuva escorre por fora", ox+60, oy+44)
lbl(lx, oy+78, "eixo inox M8", ox+6, oy+95)
lbl(lx, oy+110, "2 × rolamento 608ZZ", ox+36, oy+56)
lbl(lx, oy+128, "(lavados, sem graxa)", ox+36, oy+130)
lbl(lx, oy+180, "ímã na ponta do eixo", ox+20, oy+185)
lbl(lx, oy+206, "anemômetro: A3144 conta pulsos", ox+14, oy+208)
lbl(lx, oy+224, "cata-vento: AS5600 lê o ângulo", ox+14, oy+216)
lbl(lx, oy+262, "cabo manga até a caixa", ox+2, oy+262)

# ----- C: pluviômetro -----
painel(835, 395, "C · Pluviômetro de báscula (corte)")
qx, qy = 1320, 878
# corpo
a(f"<rect x='{qx-110}' y='{qy}' width='220' height='290' fill='#f4f6f7' stroke='#8a8f98' stroke-width='2'/>")
# funil
a(f"<path d='M{qx-110} {qy} L{qx-10} {qy+90} L{qx-10} {qy+110} L{qx+10} {qy+110} L{qx+10} {qy+90} L{qx+110} {qy}' fill='#e3e7ea' stroke='#8a8f98' stroke-width='2'/>")
a(f"<line x1='{qx-104}' y1='{qy+8}' x2='{qx+104}' y2='{qy+8}' stroke='#555' stroke-width='3' stroke-dasharray='2 2'/>")
for k in range(4):
    a(f"<path d='M{qx-2} {qy+118+k*9} q3 5 0 7 q-3 -2 0 -7z' fill='#2a7fb8'/>")
# báscula
a(f"<g transform='rotate(-12 {qx} {qy+200})'>"
  f"<path d='M{qx-80} {qy+160} L{qx-80} {qy+200} L{qx+80} {qy+200} L{qx+80} {qy+160} L{qx+72} {qy+160} L{qx+72} {qy+192} L{qx} {qy+192} L{qx-72} {qy+192} L{qx-72} {qy+160}Z' fill='url(#petg)' stroke='#8a8f98'/>"
  f"<line x1='{qx}' y1='{qy+150}' x2='{qx}' y2='{qy+196}' stroke='#8a8f98' stroke-width='4'/>"
  f"<path d='M{qx-70} {qy+190} L{qx-70} {qy+176} L{qx-4} {qy+190}Z' fill='#2a7fb8' fill-opacity='.6'/>"
  f"<rect x='{qx+60}' y='{qy+202}' width='16' height='8' fill='#c0392b'/></g>")
a(f"<circle cx='{qx}' cy='{qy+200}' r='6' fill='#5d666e'/>")
a(f"<path d='M{qx-6} {qy+200} L{qx-24} {qy+252} L{qx+24} {qy+252} L{qx+6} {qy+200}' fill='#d5dade' stroke='#8a8f98'/>")
# batentes
for x in (qx-96, qx+84):
    a(f"<rect x='{x}' y='{qy+222}' width='12' height='30' fill='#9aa1a8' stroke='#5d666e'/>")
# sensor
a(f"<rect x='{qx+62}' y='{qy+262}' width='26' height='8' fill='#1f6f3f'/><rect x='{qx+69}' y='{qy+254}' width='12' height='8' fill='#222'/>")
# fundo e dreno
a(f"<line x1='{qx-110}' y1='{qy+275}' x2='{qx+110}' y2='{qy+275}' stroke='#8a8f98' stroke-width='3'/>")
for x in (qx-60, qx-20, qx+20):
    a(f"<rect x='{x}' y='{qy+273}' width='10' height='6' fill='#f8fafb'/><path d='M{x+5} {qy+282} v12' stroke='#2a7fb8' stroke-width='2' stroke-dasharray='3 2'/>")
lx = 1455
lbl(lx, qy+12, "tela contra folhas e insetos", qx+100, qy+8)
lbl(lx, qy+50, "funil Ø 160 mm impresso", qx+70, qy+32)
lbl(lx, qy+68, "0,2 mm de chuva ≈ 4 mL por tombo", qx+70, qy+32)
lbl(lx, qy+150, "báscula (gangorra) impressa", qx+78, qy+168)
lbl(lx, qy+168, "com 2 conchinhas", qx+78, qy+168)
lbl(lx, qy+210, "ímã na báscula", qx+76, qy+186)
lbl(lx, qy+236, "batentes reguláveis (calibrar c/ seringa)", qx+96, qy+236)
lbl(lx, qy+262, "A3144 fixo: 1 pulso limpo por tombo", qx+88, qy+266)
lbl(lx, qy+300, "furos de dreno no fundo", qx+15, qy+278)
a(f"<text x='{PXL+18}' y='{qy+318}' font-size='11.5' fill='#5a6b7b'>Mesmo sensor do anemômetro (A3144 + ímã), sem contato e sem os pulsos falsos</text>")
a(f"<text x='{PXL+18}' y='{qy+334}' font-size='11.5' fill='#5a6b7b'>da bolinha do SW-520D. Nivelar a base com a bolha antes de calibrar.</text>")

a("</svg>")
open("design-final-estacao.svg", "w").write("\n".join(o))
print("ok")
