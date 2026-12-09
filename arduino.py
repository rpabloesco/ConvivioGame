from PIL import Image, ImageDraw, ImageFont
W, H = 1600, 1100
im = Image.new('RGB', (W, H), 'white')
d = ImageDraw.Draw(im)
F = lambda s: ImageFont.truetype('arialbd.ttf', s)
def text(x, y, t, s=24, c='#222222'): d.text((x, y), t, font=F(s), fill=c, anchor='mm')

d.rounded_rectangle((90, 560, 1510, 1000), 24, fill='#0b7d83')
d.rectangle((40, 640, 220, 770), fill='#b8bcc0', outline='#555555', width=3); text(130, 705, 'USB', 28)
d.rectangle((55, 880, 230, 970), fill='#1a1a1a'); text(142, 925, 'Corriente', 22, 'white')
d.rectangle((720, 790, 1180, 870), fill='#1a1a1a'); text(950, 830, 'ATmega328P', 26, '#bbbbbb')
text(520, 780, 'ARDUINO UNO', 44, 'white')

pins = ['AREF','GND','13','12','11','10','9','8',None,'7','6','5','4','3','2','TX','RX']
x, X = 300, {}
for p in pins:
    if p is None:
        x += 40; continue
    X[p] = x
    d.rectangle((x-30, 575, x+30, 635), fill='#1a1a1a')
    d.rectangle((x-9, 596, x+9, 614), fill='#777777')
    text(x, 660, p, 22, 'white')
    x += 72
text(850, 710, 'PINES DIGITALES', 24, '#bfe8ea')

RED, GREEN, BLUE, YELLOW, GREY, BLACK = '#e0262b', '#14933f', '#1c6fe0', '#e0ac00', '#7b3fb0', '#111111'
wires = [('GND','GND','riel azul',BLACK,80), ('12','Buzzer','pata +',GREY,200),
         ('11','Botón','amarillo',YELLOW,80), ('10','Botón','azul',BLUE,200),
         ('9','Botón','verde',GREEN,80), ('8','Botón','rojo',RED,200),
         ('5','LED','amarillo',YELLOW,80), ('4','LED','azul',BLUE,200),
         ('3','LED','verde',GREEN,80), ('2','LED','rojo',RED,200)]
for pin, a, b, color, y in wires:
    x = X[pin]
    d.line((x, y+90, x, 605), fill=color, width=12)
    d.ellipse((x-12, 593, x+12, 617), fill=color, outline='white', width=3)
    d.rounded_rectangle((x-66, y, x+66, y+96), 12, fill='white', outline=color, width=6)
    text(x, y+30, a, 25); text(x, y+66, b, 23)

for i in range(6):
    for bx in (560 + i*44, 960 + i*44):
        d.rectangle((bx-20, 945, bx+20, 985), fill='#1a1a1a')
text(670, 918, 'POWER (sin cables)', 22, '#bfe8ea')
text(1070, 918, 'ANALOG (sin cables)', 22, '#bfe8ea')
text(800, 1050, '10 cables en total. No se usa 5V.', 34)
im.save('esquema_arduino.png')
