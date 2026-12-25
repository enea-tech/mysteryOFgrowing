import base64,sys
g=open('garage.py').read().replace("open('garage.svg','w').write(svg)","")
if len(sys.argv)>2:
    i=g.index("for p in([(836,372)");g=g[:i]+g[g.index("\n",i)+1:]
q='_n' if len(sys.argv)>2 else ''
d={};exec(compile(g,'g','exec'),d);base,svg,W,H=d['base'],d['svg'],d['W'],d['H']
if sys.argv[1]=='1':
    i=svg.index('<defs>');j=svg.index('</defs>')+7;open(f'garage_base{q}.svg','w').write(svg[:j]+base+'</svg>')
else:
    b=base64.b64encode(open(f'fin/garage_base{q}.png','rb').read()).decode();k=svg.index(base);s=svg[:k]+f'<image href="data:image/png;base64,{b}" width="{W}" height="{H}"/>'+svg[k+len(base):]
    # la luce viola dipinta e' gia' nella finitura: meno velo piatto sopra
    s=s.replace('fill="#8274a0" opacity=".5"','fill="#8c7ea8" opacity=".42"');
    if not q:open('garage_f.svg','w').write(s);sys.exit()
    n=("<g transform='translate(108 6)'>"+''.join(f'<path d="{q}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>' for q in["M804 408C772 408 772 338 804 338C836 338 836 408 804 408Z"] for c,w,e in(('#ff8a3d',34,'filter="url(#b1)" opacity=".95"'),('#ffa45e',14,''),('#fff1d6',5,'')))+"</g>")
    open('garage_fn.svg','w').write(s.replace('<g style="mix-blend-mode:screen">',n+'<g style="mix-blend-mode:screen">',1))
