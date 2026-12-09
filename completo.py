from PIL import Image, ImageDraw, ImageFont
exec("def wire" + open("dibujar.py", encoding="utf-8").read().split("def wire")[1].split("leds = [")[0])
src = r'C:\Users\Pablo\AppData\Local\Temp\claude\1b3060368dd70de7\5eaa3c5e-0599-4df9-baea-3c8fdadef524\images\1.jpg'
X0, Y0 = 80, 440
im = Image.open(src).convert('RGB').crop((X0,Y0,660,850)).resize((1740,1230), 3)
d = ImageDraw.Draw(im)
font = ImageFont.truetype('arialbd.ttf', 28)
def P(x, y): return ((x-X0)*3, (y-Y0)*3)
col = lambda n: 130 + (n-1)*15.0
ROW = dict(a=570, b=584, c=599, d=613, e=627)
def hole(n, r): return P(col(n), ROW[r])
BLACK, ORANGE, BROWN = '#222222', '#e8721c', '#b4520a'
colors = ['#e0262b', '#14933f', '#1c6fe0', '#f2c200']

for i, (start, railx) in enumerate(zip([1,8,15,22], [195,283,403,492])):
    lng, sht = start+3, start+4
    wire([hole(sht,'a'), P(railx,513)], BLACK)
    a, b = hole(start,'c'), hole(lng,'c')
    wire([a, b], '#8a8a8a', 5)
    d.rounded_rectangle((a[0]+28, a[1]-15, b[0]-28, b[1]+15), 9, fill='#e8c58a', outline='#5a3a10', width=3)
    for k, c in enumerate(['#c0201c','#c0201c','#6b3e1e']):
        x = a[0]+44+k*17
        d.rectangle((x, a[1]-14, x+7, a[1]+14), fill=c)
    p, q = hole(lng,'d'), hole(sht,'d')
    wire([p, q], '#8a8a8a', 5)
    cx, cy = (p[0]+q[0])/2, p[1]
    d.ellipse((cx-27, cy-27, cx+27, cy+27), fill=colors[i], outline='white', width=4)
    d.text((cx-12, cy), '+', font=font, fill='white', anchor='mm')
    d.text((cx+13, cy), '-', font=font, fill='white', anchor='mm')
    wire([hole(start,'e'), P(col(start),648)], ORANGE)
    label(P(col(start)+2, 658), f'Pin {2+i}', BROWN)
    for n, off in ((start,0), (lng,-14), (sht,14)):
        label((hole(n,'a')[0]+off, P(0,555)[1]), str(n), BLACK)

    n1, n2 = start+1, start+3
    x1, x2 = col(n1), col(n2)
    label(P((x1+x2)/2, 678), f'{n1} y {n2}', BLACK)
    wire([P(x1,730), P(x1,762)], ORANGE)
    label(P(x1, 773), f'Pin {8+i}', BROWN)
    wire([P(x2,730), P(x2,811)], BLACK)
    for x in (x1, x2):
        wire([P(x,700), P((x1+x2)/2,700)], '#8a8a8a', 5)
    c = P((x1+x2)/2, 704)
    d.ellipse((c[0]-45, c[1]-45, c[0]+45, c[1]+45), fill='#303030', outline='white', width=4)
    d.ellipse((c[0]-27, c[1]-27, c[0]+27, c[1]+27), fill=colors[i])

g = P(137,513)
wire([g, P(137,468)], BLACK)
label((P(137,0)[0]+110, P(0,458)[1]), 'Al GND del Arduino', BLACK)
wire([P(521,513), P(521,811)], BLACK)
label(P(521, 830), 'Puente GND', BLACK)

xp, xn = col(31), col(34)
label(P((xp+xn)/2, 658), '31 y 34', BLACK)
wire([P(xp,730), P(xp,762)], ORANGE)
label(P(xp-6, 773), 'Pin 12', BROWN)
wire([P(xn,730), P(622,811)], BLACK)
c = P((xp+xn)/2, 703)
d.ellipse((c[0]-95, c[1]-95, c[0]+95, c[1]+95), fill='#1a1a1a', outline='white', width=4)
label((c[0], c[1]-30), 'Buzzer', '#555555')
d.text((P(xp,0)[0], c[1]+40), '+', font=font, fill='white', anchor='mm')
d.text((P(xn,0)[0], c[1]+40), '-', font=font, fill='white', anchor='mm')
im.save('esquema_completo.png')
