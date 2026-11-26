"""Geometry quiz diagrams. Labels contain givens, never worked answers."""
import math
from unit_test_visuals_common import (canvas, label, line, polygon, dot, arrow,
    arc, angle, right, dimension, midlabel, prism, Plot, BLUE, INK, ORANGE, PALE, GRAY)


def polar(c, r, degrees):
    t = math.radians(degrees)
    return c[0] + r * math.cos(t), c[1] - r * math.sin(t)


def rectangle(d, box, bottom='', left='', inside=''):
    l, t, r, b = box
    polygon(d, [(l,t),(r,t),(r,b),(l,b)])
    if bottom: label(d, ((l+r)/2,b+45), bottom, size=30)
    if left: label(d, (l-75,(t+b)/2), left, size=30)
    if inside: label(d, ((l+r)/2,(t+b)/2), inside, size=28)


def triangle(d, points, sides=('', '', ''), names=('', '', '')):
    polygon(d, points)
    # Points are left base, right base, top.
    a,b,c = points
    for p,q,text,off in [(a,b,sides[0],(0,45)),(b,c,sides[1],(65,0)),(c,a,sides[2],(-65,0))]:
        if text: midlabel(d,p,q,text,off,size=30)
    for p,name,off in zip(points,names,[(-30,25),(30,25),(0,-40)]):
        if name: label(d,(p[0]+off[0],p[1]+off[1]),name,size=30)


def plot_picture(key):
    specs = {
      (5,12,14): ('A route on the coordinate plane',(0,9,0,8),'Follow the route from (1, 2).'),
      (6,9,11): ('Rectangle with opposite corners given',(-6,7,-4,8),'Find the area.'),
      (6,9,15): ('A triangle on the coordinate plane',(-4,8,-1,9),'Find the area.'),
      (8,6,13): ('Reflect the point across x = 3',(-3,9,-5,5),'Find the reflected x-coordinate.'),
      (9,15,13): ('Dilate P about centre C',(-1,9,-4,6),'Scale factor = 3/2. The image point is not drawn.'),
      (9,16,11): ('Two reflection lines',(-2,7,-4,4),'Reflect across x = 1, then across x = 4.'),
      (10,12,12): ('Focus and directrix',(-3,7,-3,7),'Find the vertex of the parabola.'),
      (10,12,14): ('Endpoints of a circle diameter',(-4,8,-1,9),'The segment is a diameter. Find the radius.'),
      (12,5,11): ('Ellipse: (x - 2)²/25 + (y + 1)²/9 = 1',(-5,9,-6,4),'Find both foci. Foci are not marked.'),
      (12,5,13): ('Ellipse: given foci and point',(-7,7,-6,6),'Foci: (-3, 0), (3, 0). The ellipse passes through (0, 4).'),
      (12,6,11): ('Two vectors',(-5,5,-6,7),'Find the magnitude of 2u + v. The resultant is not drawn.'),
    }
    title,bounds,note=specs[key]
    p=Plot(title,bounds,equal_aspect=True,note=note)
    d=p.draw
    def point(x,y,text,off=(58,-30)):
        a=p.xy(x,y);dot(d,a)
        label(d,(a[0]+off[0],a[1]+off[1]),text,size=25)
    def path(points,close=False):
        vertices=[p.xy(*v) for v in points]
        line(d,vertices+([vertices[0]] if close else []),width=5)
    if key==(5,12,14):
        pts=[(1,2),(7,2),(7,6),(4,6)]
        for a,b in zip(pts,pts[1:]): arrow(d,p.xy(*a),p.xy(*b))
        for x,y in pts: point(x,y,f'({x}, {y})')
    elif key==(6,9,11):
        path([(-4,-2),(5,-2),(5,6),(-4,6)],True)
        point(-4,-2,'(-4, -2)',(0,35));point(5,6,'(5, 6)')
    elif key==(6,9,15):
        path([(-2,1),(6,1),(6,7)],True)
        for x,y in [(-2,1),(6,1),(6,7)]:point(x,y,f'({x}, {y})')
    elif key==(8,6,13):
        line(d,[p.xy(3,-5),p.xy(3,5)],ORANGE,4,True)
        label(d,p.xy(3.9,4.2),'x = 3',ORANGE,25)
        point(7,-2,'(7, -2)',(-65,-35))
    elif key==(9,15,13):
        point(1,-2,'C (1, -2)',(80,-30));point(5,2,'P (5, 2)',(80,-30))
        line(d,[p.xy(1,-2),p.xy(5,2)],GRAY,3,True)
    elif key==(9,16,11):
        for x in (1,4):
            line(d,[p.xy(x,-4),p.xy(x,4)],ORANGE,4,True)
            label(d,p.xy(x+0.6,3.3),f'x = {x}',ORANGE,25)
    elif key==(10,12,12):
        point(2,5,'F (2, 5)',(80,-35))
        line(d,[p.xy(-3,-1),p.xy(7,-1)],ORANGE,4,True)
        label(d,p.xy(4,-1.7),'directrix y = -1',ORANGE,25)
    elif key==(10,12,14):
        path([(-2,1),(6,7)])
        point(-2,1,'(-2, 1)',(0,-35));point(6,7,'(6, 7)',(0,-35))
    elif key in [(12,5,11),(12,5,13)]:
        cx,cy,rx,ry=(2,-1,5,3) if key==(12,5,11) else (0,0,5,4)
        pts=[(cx+rx*math.cos(t*math.pi/180),cy+ry*math.sin(t*math.pi/180)) for t in range(361)]
        if key==(12,5,11): path(pts)
        if key==(12,5,13):
            point(-3,0,'F1',(-25,35));point(3,0,'F2',(25,35));point(0,4,'(0, 4)',(65,-25))
    elif key==(12,6,11):
        for x,y,text in [(3,-4,'u = (3, -4)'),(-2,5,'v = (-2, 5)')]:
            arrow(d,p.xy(0,0),p.xy(x,y),BLUE,5)
            a=p.xy(x,y); label(d,(a[0],a[1]-35),text,size=26)
    return p.image


def solid(d,center,radius,height,kind,rlabel,hlabel):
    x,y=center; top=y-height
    if kind=='cone':
        polygon(d,[(x-radius,y),(x,top),(x+radius,y)])
        d.ellipse((x-radius,y-40,x+radius,y+40),fill=PALE,outline=BLUE,width=4)
    else:
        d.rectangle((x-radius,top,x+radius,y),fill=PALE)
        d.ellipse((x-radius,y-40,x+radius,y+40),fill=PALE,outline=BLUE,width=4)
        line(d,[(x-radius,top),(x-radius,y)]);line(d,[(x+radius,top),(x+radius,y)])
        d.ellipse((x-radius,top-40,x+radius,top+40),fill='white',outline=BLUE,width=4)
    line(d,[(x,top),(x,y)],GRAY,3,True)
    line(d,[(x,y),(x+radius,y)],ORANGE,3)
    label(d,(x+radius/2,y+70),rlabel,ORANGE,27)
    dimension(d,(x+radius+55,top),(x+radius+55,y),hlabel,(70,0))


def draw_geometry(key):
    if key in {(5,12,14),(6,9,11),(6,9,15),(8,6,13),(9,15,13),(9,16,11),
               (10,12,12),(10,12,14),(12,5,11),(12,5,13),(12,6,11)}:
        return plot_picture(key)
    title={
      (1,3,15):'A strip cut into four equal pieces', (2,8,11):'Four separate shapes',
      (2,8,12):'A rectangle of equal squares', (3,9,14):'Which shape cannot belong?',
      (3,10,14):'Cover a rectangle with equal-area tiles', (3,11,11):'Find the missing width',
      (3,11,13):'A triangular garden', (4,11,11):'Four lines in a plane',
      (4,11,12):'A right triangle with two equal sides', (4,12,12):'Angles around a point',
      (4,13,12):'Find the perimeter', (4,13,14):'A garden with an inside path',
      (5,11,12):'Find the height of the prism', (5,16,11):'Two equal angles in a triangle',
      (5,16,14):'Classify the triangle', (6,8,15):'A rectangle joined to a triangle',
      (6,10,11):'Find the total surface area', (7,8,12):'A rectangle and its scaled copy',
      (7,9,15):'Perimeter of a semicircle', (8,5,12):'Find the height of a cone',
      (9,17,13):'Two triangles sharing a side', (10,8,12):'An angle bisector',
      (10,8,13):'Altitude to the hypotenuse', (10,9,13):'Area of a right triangle',
      (10,10,11):'A cylinder and a cone', (10,11,11):'A sector of a circle',
      (10,11,12):'A chord and its distance from the centre',
      (11,8,12):'An angle in quadrant II', (12,2,14):'Two sides and the included angle',
    }[key]
    note='Diagram not to scale. Use the given measurements.'
    if key in [(1,3,15),(2,8,11),(2,8,12),(3,9,14)]:note=''
    im,d=canvas(title,note)
    if key==(1,3,15):
        rectangle(d,(200,420,1080,580))
        for x in (420,640,860):line(d,[(x,420),(x,580)])
        dimension(d,(200,350),(640,350),'6 blocks',(0,-40))
        dimension(d,(200,660),(1080,660),'? blocks')
        label(d,(640,780),'All four pieces have the same length.',size=30)
    elif key==(2,8,11):
        for x in (150,430):polygon(d,[(x,620),(x+110,350),(x+220,620)])
        rectangle(d,(720,350,920,620));rectangle(d,(1010,390,1210,590))
    elif key==(2,8,12):
        rectangle(d,(340,280,940,730))
        for x in (490,640,790):line(d,[(x,280),(x,730)])
        for y in (430,580):line(d,[(340,y),(940,y)])
        d.rectangle((340,580,940,730),fill='#fce8dc',outline=BLUE,width=4)
        for x in (490,640,790):line(d,[(x,580),(x,730)])
        label(d,(640,800),'Remove the shaded row.',ORANGE,30)
    elif key==(3,9,14):
        rectangle(d,(180,220,420,460));label(d,(300,510),'A) square')
        rectangle(d,(730,260,1090,440));label(d,(910,510),'B) rectangle')
        polygon(d,[(180,800),(300,600),(420,800)]);label(d,(300,850),'C) triangle')
        polygon(d,[(700,720),(900,610),(1100,720),(900,830)]);label(d,(900,875),'D) rhombus')
    elif key in [(3,10,14),(3,11,11),(4,13,12)]:
        bottom,left,inside={
          (3,10,14):('9 cm','6 cm','Each tile has area 3 cm²'),
          (3,11,11):('11 cm','? cm','Perimeter = 34 cm'),
          (4,13,12):('? cm','8 cm','Area = 96 cm²')}[key]
        rectangle(d,(330,300,990,720),bottom,left,inside)
    elif key==(3,11,13):
        triangle(d,[(330,730),(950,730),(640,260)],('? m','13 m','13 m'))
        label(d,(640,160),'Perimeter = 40 m',size=32)
    elif key==(4,11,11):
        for y,name in [(350,'m'),(650,'n')]:
            line(d,[(220,y),(1070,y)]);label(d,(1120,y),name,size=34)
        for x,name in [(430,'p'),(830,'q')]:
            line(d,[(x,200),(x,800)]);label(d,(x,150),name,size=34)
        right(d,(430,250),(430,350),(550,350));right(d,(430,550),(430,650),(550,650))
        label(d,(640,870),'m and n are perpendicular to p; q is parallel to p.',size=28)
    elif key in [(4,11,12),(5,16,14),(10,9,13)]:
        degrees={(4,11,12):45,(5,16,14):35,(10,9,13):30}[key]
        a,b=(300,740),(960,740);c=(960,740-660*math.tan(math.radians(degrees)))
        if degrees==45:a,b,c=(400,740),(930,740),(930,210)
        triangle(d,[a,b,c]);right(d,a,b,c)
        if key==(4,11,12):
            midlabel(d,a,b,'equal',(0,45));midlabel(d,b,c,'equal',(65,0))
            angle(d,b,a,c,'?',r=70,offset=120);angle(d,a,c,b,'?',r=70,offset=120)
        else:
            angle(d,b,a,c,f'{degrees}°',r=90,offset=155)
            if key==(5,16,14):angle(d,a,c,b,'55°',r=85,offset=140)
            else:midlabel(d,a,c,'20',(-45,-35))
    elif key==(4,12,12):
        center=(640,510);angles=[0,90,215,300,360]
        for t in angles[:-1]:line(d,[center,polar(center,330,t)])
        for a,b,text in zip(angles,angles[1:],['90°','125°','85°','?']):
            arc(d,center,105,a,b);label(d,polar(center,185,(a+b)/2),text,ORANGE,32)
    elif key==(4,13,14):
        rectangle(d,(280,260,1000,740),'12 m','8 m')
        polygon(d,[(400,380),(880,380),(880,620),(400,620)],fill='#dcebdc')
        dimension(d,(400,260),(400,380),'2 m',(-60,0))
        label(d,(640,500),'planting region',size=30)
        label(d,(640,690),'path: 2 m wide on every side',size=25)
    elif key in [(5,11,12),(6,10,11)]:
        dims=('9 cm','5 cm','h = ?') if key==(5,11,12) else ('6 cm','5 cm','h = ?')
        prism(d,dimensions=dims)
        label(d,(640,160),'Volume = '+('360' if key==(5,11,12) else '180')+' cm³',size=34)
    elif key==(5,16,11):
        # Vertex angle 100°, base angles equal (not labelled numerically).
        a,b,c=(260,720),(1020,720),(640,720-380/math.tan(math.radians(50)))
        triangle(d,[a,b,c]);angle(d,a,c,b,'100°',r=75,offset=130)
        angle(d,b,a,c,'?',r=85,offset=140);angle(d,a,b,c,'?',r=85,offset=140)
        label(d,(640,820),'The two base angles are equal.',size=30)
    elif key==(6,8,15):
        rectangle(d,(360,470,920,800),'7 m','5 m')
        polygon(d,[(360,470),(920,470),(640,180)])
        line(d,[(640,180),(640,470)],GRAY,3,True)
        right(d,(640,180),(640,470),(920,470))
        label(d,(730,320),'h = ?',size=30);label(d,(640,630),'Total area = 56 m²',size=30)
    elif key==(7,8,12):
        rectangle(d,(180,430,540,670),'6 cm','4 cm','original')
        rectangle(d,(720,340,1170,640),'? cm','? cm','Area = 54 cm²')
        label(d,(945,740),'scaled copy',size=30)
    elif key==(7,9,15):
        center=(640,660);pts=[polar(center,330,t) for t in range(181)]
        polygon(d,pts);line(d,[center,polar(center,330,60)],ORANGE)
        label(d,(790,480),'7 cm',ORANGE,32)
        label(d,(640,770),'Include the straight diameter in the perimeter.',size=28)
    elif key==(8,5,12):
        solid(d,(580,740),210,460,'cone','r = 4 cm','h = ?')
        label(d,(640,160),'Volume = 96π cm³',size=34)
    elif key==(9,17,13):
        a,b,c,e=(280,500),(580,220),(1000,500),(580,780)
        polygon(d,[a,b,c,e]);line(d,[a,c],ORANGE)
        for p,text,off in [(a,'A',(-40,0)),(b,'B',(0,-40)),(c,'C',(40,0)),(e,'D',(0,40))]:
            label(d,(p[0]+off[0],p[1]+off[1]),text,size=32)
        label(d,(640,140),'AB = AD and BC = DC',size=32)
        label(d,(640,870),'AC is shared by both triangles.',size=28)
    elif key==(10,8,12):
        b,c=(260,740),(1060,740)
        # BC=20, AB=10, AC=15; the angle bisector divides BC in ratio 2:3.
        a=(535,740-math.sqrt(400**2-275**2));p=(580,740)
        triangle(d,[b,c,a],('BC = 20','AC = 15','AB = 10'),('B','C','A'))
        line(d,[a,p],ORANGE);label(d,(580,790),'D',ORANGE,30)
        label(d,(640,200),'AD bisects angle A. Find BD.',size=30)
    elif key==(10,8,13):
        a,b,c=(260,720),(1040,720),(500,360);p=(500,720)
        triangle(d,[a,b,c]);line(d,[c,p],ORANGE)
        right(d,c,p,b);right(d,a,c,b)
        midlabel(d,a,p,'4',(0,45));midlabel(d,p,b,'9',(0,45))
        label(d,(560,550),'h = ?',ORANGE,30)
    elif key==(10,10,11):
        solid(d,(300,720),140,370,'cylinder','r = 3','h = 8')
        solid(d,(900,720),140,370,'cone','r = 3','h = 8')
        label(d,(300,220),'cylinder',size=32);label(d,(900,220),'cone',size=32)
    elif key==(10,11,11):
        center=(600,530);r=300
        d.ellipse((300,230,900,830),outline=BLUE,width=4)
        polygon(d,[center]+[polar(center,r,t) for t in range(76)])
        arc(d,center,95,0,75);label(d,polar(center,150,37.5),'75°',ORANGE,32)
        midlabel(d,center,polar(center,r,0),'12 cm',(0,45))
    elif key==(10,11,12):
        center=(640,500);r=300;left=(400,680);end=(880,680)
        d.ellipse((340,200,940,800),outline=BLUE,width=4)
        line(d,[left,end],BLUE,5);line(d,[center,(640,680)],ORANGE)
        right(d,center,(640,680),end);line(d,[center,end],GRAY,3,True)
        dot(d,center);label(d,(605,470),'O');label(d,(565,590),'6 cm',ORANGE,30)
        dimension(d,(400,850),(880,850),'16 cm');label(d,(800,555),'r = ?',size=30)
    elif key==(11,8,12):
        center=(700,650);end=(280,475)
        arrow(d,(150,650),(1120,650),INK,3);arrow(d,(700,800),(700,180),INK,3)
        arrow(d,center,end);line(d,[end,(280,650),center],GRAY,3,True)
        right(d,end,(280,650),center)
        angle(d,(1120,650),center,end,'θ',r=100,offset=145)
        label(d,(640,120),'sin θ = 5/13; θ is in quadrant II',size=32)
        label(d,(1100,690),'+x');label(d,(745,200),'+y')
    elif key==(12,2,14):
        a,b=(320,740),(960,740);c=polar(a,400,60)
        triangle(d,[a,b,c],('8','?','5'));angle(d,b,a,c,'60°',r=85,offset=145)
    else:
        raise ValueError(f'No geometry drawing for {key}')
    return im
