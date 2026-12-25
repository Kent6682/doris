import json
def street():
    m=lambda n,x,y:f'<circle class="nb" cx="{x}" cy="{y}" r="19"/><text class="nt" x="{x}" y="{y+8}" text-anchor="middle">{n}</text>'
    win=''.join(f'<path class="wn" d="M{x} {y+62}V{y+18}a17 17 0 0 1 34 0V{y+62}z"/>' for y in(150,262) for x in(332,396,460,524,588))
    arch=''.join(f'<path class="dk" d="M{x} 500V420a26 26 0 0 1 52 0V500z"/>' for x in(326,398,542,614-26))
    far=''.join(f'<rect class="fr" x="{x}" y="{y}" width="{w}" height="{470-y}"/>' for x,y,w in((0,250,90),(84,200,80),(160,280,110),(660,230,110),(764,290,90),(850,210,116)))
    roof='M690 330q70-6 88-44q18 38 88 44l-8 18H698z'
    return f'''<svg class="map scene" viewBox="0 0 960 600" role="img" aria-label="晚清上海街頭想像圖，標出六種新事物"><rect class="sk" width="960" height="600"/><circle class="su" cx="812" cy="112" r="46"/>{far}
<rect class="b1" x="300" y="112" width="352" height="388"/><rect class="b2" x="300" y="112" width="352" height="22"/><rect class="b2" x="300" y="232" width="352" height="12"/><rect class="b2" x="300" y="346" width="352" height="16"/><path class="b2" d="M400 112l76-46 76 46z"/>{win}{arch}<rect class="sg" x="414" y="366" width="124" height="36"/><text class="sgt" x="476" y="393" text-anchor="middle">洋　行</text><path class="dk" d="M452 500V424h48V500z"/>
<rect class="b3" x="706" y="346" width="144" height="154"/><path class="rf" d="{roof}"/><rect class="dk" x="752" y="410" width="52" height="90"/><path class="ln" d="M720 372h24v40h-24zM812 372h24v40h-24z"/>
<rect class="gd" y="500" width="960" height="100"/><path class="cb" d="M0 512H960"/>
<path class="ps" d="M212 500V96M182 120h60M188 148h48M922 500V96M892 120h60M898 148h48"/><path class="wr" d="M0 128Q100 150 186 116Q560 190 898 116Q940 134 960 128M0 156Q100 178 192 144Q560 222 902 144Q940 160 960 156"/>
<path class="ps" d="M92 540V330"/><path class="lp" d="M74 330l8-44h20l8 44zM80 286l12-16 12 16z"/><circle class="gl" cx="92" cy="308" r="34"/>
<g class="rk"><circle cx="318" cy="534" r="38"/><path d="M318 496v76M280 534h76M291 507l54 54M345 507l-54 54"/></g><path class="st" d="M286 506l8-66h62l14 62z"/><path class="cn" d="M280 444q-4-60 58-62l8 14q-30 10-28 50z"/><path class="sf" d="M362 500L468 474"/>
<g class="pp"><circle cx="478" cy="420" r="15"/><path d="M462 436h34l6 58h-46zM462 494l-14 54h16l14-40 16 40h16l-14-54z"/><circle cx="626" cy="428" r="15"/><path d="M606 444h40l8 104h-56z"/></g>
<rect class="nw" x="652" y="446" width="56" height="70" /><text class="nwt" x="680" y="478" text-anchor="middle">申</text><text class="nwt" x="680" y="506" text-anchor="middle">報</text><path class="ps t" d="M656 516l-6 34M704 516l6 34"/>
<g class="tp"><path d="M842 552V476q0-14 14-14h26v16h-20q-6 0-6 8v66z"/><path d="M838 552h28v10h-28zM850 462v-14h-14M850 448h14"/></g><path class="wt2" d="M874 482v44"/><path class="bk" d="M856 530h36l-5 32h-26z"/>
{m(1,140,300)}{m(2,622,86)}{m(3,560,196)}{m(4,254,470)}{m(5,730,466)}{m(6,918,520)}</svg>'''
def may4():
    def b(x,y,w,h,t,s,c=''):
        return f'<g class="fb {c}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/><text class="ft" x="{x+w/2}" y="{y+(h/2-5 if s else h/2+9)}" text-anchor="middle">{t}</text>'+(f'<text class="fs" x="{x+w/2}" y="{y+h/2+24}" text-anchor="middle">{s}</text>' if s else '')+'</g>'
    A=lambda d,c='':f'<path class="way {c}" d="{d}" marker-end="url(#ah)"/>'
    return '<svg class="map fc" viewBox="0 0 960 640" role="img" aria-label="新文化運動與五四運動的關係流程圖">'+\
     b(40,30,400,84,'新文化運動','1915 年起・思想','v1')+b(520,30,400,84,'山東問題','1914 日本占領・1915 二十一條','v2')+\
     b(40,176,400,84,'民主、科學、白話文','《新青年》、北京大學','v1')+b(520,176,400,84,'巴黎和會','1919 山東權益轉給日本','v2')+\
     b(210,322,540,92,'五四運動','1919 年 5 月 4 日，學生遊行，罷課、罷市、罷工','v3')+\
     b(40,490,270,110,'外交結果','拒簽和約、1922 歸還山東','v2')+b(345,490,270,110,'政治影響','1921 中國共產黨成立','v3')+b(650,490,270,110,'社會影響','女性、學生、兒童受重視','v1')+\
     A('M240 114V168')+A('M720 114V168')+A('M240 260L330 314')+A('M720 260L630 314')+A('M330 414L180 482')+A('M480 414V482')+A('M630 414L780 482')+'</svg>'
GDP='-27.3 -5.6 10.3 18.2 17.0 10.6 -5.8 -4.1 16.9 19.3 7.1 3.8 7.8 2.3 8.7 -1.6 7.6 11.3 7.6 7.8 5.1 9.0 10.8 15.2 13.4 8.9 11.7 11.2 4.2 3.9 9.4 14.3 13.9 13.1 11.0 10.0 9.3 7.9 7.7 8.6 8.3 9.2 10.1 10.1 11.5 12.7 14.2 9.7 9.4 10.6 9.5 7.9 7.8 7.5 7.0 6.8 6.9 6.8 6.1 2.3 8.6 3.1 5.4 5.0'.split()
assert len(GDP)==64
def gdp():
    W,H=960,620;x0,x1,y0,yb=92,945,120,600;lo,hi=-30,22
    Y=lambda v:y0+(hi-v)/(hi-lo)*(yb-y0-20);st=(x1-x0)/64
    o='<svg class="map ch" viewBox="0 0 960 620" role="img" aria-label="中國 1961 到 2024 年經濟成長率柱狀圖"><rect class="cbg" width="960" height="620"/>'
    X=lambda y:x0+(y-1961)*st
    for a,b,t,c in((1961,1962,'大饑荒','z1'),(1966,1977,'文化大革命','z2'),(1979,2025,'改革開放之後','z3')):
        o+=f'<rect class="{c}" x="{X(a):.0f}" y="64" width="{X(b)-X(a):.0f}" height="{yb-64}"/>'
    o+=f'<text class="ct" x="{X(1961)-4:.0f}" y="50">大饑荒</text><text class="ct" x="{X(1966):.0f}" y="94">文化大革命</text><text class="ct" x="{X(1979)+8:.0f}" y="94">改革開放之後</text>'
    for v in(-20,-10,0,10,20):
        o+=f'<path class="{"ax0" if v==0 else "ax"}" d="M{x0} {Y(v):.0f}H{x1}"/><text class="tk" x="{x0-10}" y="{Y(v)+7:.0f}" text-anchor="end">{v}%</text>'
    for i,g in enumerate(GDP):
        v=float(g);yr=1961+i;a,b=sorted((Y(v),Y(0)));x=x0+i*st
        o+=f'<g class="br{" ng" if v<0 else ""}" data-t="{yr} 年：{g}%"><rect class="hit" x="{x:.1f}" y="64" width="{st:.1f}" height="{yb-64}"/><rect class="bb" x="{x+1.5:.1f}" y="{a:.1f}" width="{st-3:.1f}" height="{b-a:.1f}" rx="2"/></g>'
    for y in(1961,1978,1989,2001,2010,2024): o+=f'<text class="tk" x="{X(y)+st/2:.0f}" y="{yb+12}" text-anchor="{"end" if y==2024 else "middle"}">{y}</text>'
    o+=f'<text class="ct" x="{X(1989)-2:.0f}" y="{Y(-2):.0f}" dy="22">1989 六四</text><text class="ct" x="{X(2001):.0f}" y="{Y(-2):.0f}" dy="22">2001 加入 WTO</text><text class="tk" x="{X(1963)+8:.0f}" y="{Y(-26):.0f}">1961 年 −27.3%</text></svg>'
    rows=''.join(f'<span>{1961+i}：{g}%</span>' for i,g in enumerate(GDP))
    return o+f'<details class="dt"><summary>看每年數字</summary><div class="nums">{rows}</div></details>'
