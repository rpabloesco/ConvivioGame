exec(open('dibujar.py', encoding='cp1252').read().split("leds = [")[0])
X0, Y0 = 490, 450
im = Image.open(src).convert('RGB').crop((X0,Y0,1060,860)).resize((1710,1230), 3)
d = ImageDraw.Draw(im)
def P(x, y): return ((x-X0)*3, (y-Y0)*3)
col = lambda n: 130 + (n-1)*14.93
BLACK = '#222222'

wire([P(519,513), P(519,811)], BLACK)
label((P(519,0)[0]+45, P(0,845)[1]), 'Puente GND', BLACK)

for n, pin, color, name, railx in [(31,8,'#e0262b','Rojo',622), (36,9,'#14933f','Verde',690),
                                   (41,10,'#1c6fe0','Azul',758), (46,11,'#f2c200','Amar.',830)]:
    x1, x2 = col(n), col(n+2)
    top = P(x1, 614)
    wire([top, P(x1, 560)], '#e8721c')
    label(P(x1+4, 551), f'Pin {pin}', '#b4520a')
    wire([P(x2, 686), P(railx, 811)], BLACK)
    a, b = P(x1-5, 625), P(x2+5, 675)
    for x in (x1, x2):
        for y in (627, 672):
            px, py = P(x, y)
            d.ellipse((px-10, py-10, px+10, py+10), fill='#c8c8c8', outline='#444444', width=2)
    d.rounded_rectangle((a[0], a[1]+12, b[0], b[1]-12), 10, fill='#303030', outline='white', width=3)
    c = P((x1+x2)/2, 650)
    d.ellipse((c[0]-30, c[1]-30, c[0]+30, c[1]+30), fill=color, outline='white', width=3)
    label((c[0], P(0,596)[1]), f'{n} y {n+2}', '#000000')

xp, xn = col(53), col(56)
wire([P(xp,730), P(xp,768)], '#e8721c')
label((P(xp,0)[0]-35, P(0,776)[1]), 'Pin 12', '#b4520a')
wire([P(xn,730), P(970,811)], BLACK)
c = P((xp+xn)/2, 700)
d.ellipse((c[0]-100, c[1]-100, c[0]+100, c[1]+100), fill='#1a1a1a', outline='white', width=4)
d.ellipse((c[0]-14, c[1]-14, c[0]+14, c[1]+14), fill='#777777')
for x, s in ((xp,'+'), (xn,'-')):
    d.text((P(x,0)[0], c[1]+45), s, font=font, fill='white', anchor='mm')
label((c[0], c[1]-55), 'Buzzer', '#555555')
label((c[0], P(0,596)[1]), '53 y 56', '#000000')
im.save('esquema_botones_buzzer.png')
