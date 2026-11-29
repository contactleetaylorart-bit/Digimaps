"""Assemble the DM screen inserts and render dm-screen-inserts.pdf (A4, one panel per sheet)."""
import pathlib, subprocess, sys
import wheel
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent

def moon(kind, size=18):
    r=8; base=f'<circle r="{r}" fill="#2f241a" stroke="#58180d" stroke-width=".8"/>'
    lit="#fbf6e8"
    if kind=="full": shape=f'<circle r="{r}" fill="{lit}" stroke="#58180d" stroke-width=".8"/>'
    elif kind=="new": shape=base
    elif kind=="fq": shape=base+f'<path d="M0,-{r} A{r},{r} 0 0 1 0,{r} Z" fill="{lit}"/>'+f'<circle r="{r}" fill="none" stroke="#58180d" stroke-width=".8"/>'
    else: shape=base+f'<path d="M0,-{r} A{r},{r} 0 0 0 0,{r} Z" fill="{lit}"/>'+f'<circle r="{r}" fill="none" stroke="#58180d" stroke-width=".8"/>'
    return f'<svg width="{size}" height="{size}" viewBox="-9 -9 18 18">{shape}</svg>'

CORNER = ('<svg class="corner {c}" viewBox="0 0 40 40"><path d="M3,37 L3,3 L37,3" fill="none" stroke="#58180d" stroke-width="2.2"/>'
          '<path d="M8,30 Q8,8 30,8" fill="none" stroke="#9c7a3c" stroke-width="1"/>'
          '<rect x="0" y="0" width="9" height="9" transform="translate(3,3) rotate(45) translate(-4.5,-4.5)" fill="#c9ad6a" stroke="#58180d" stroke-width="1.2"/></svg>')

def crops():
    # trim box: 6in x 8in centred on A4; marks sit 4mm outside the trim, 7mm long
    out=[]
    L=f"calc((210mm - 6in)/2)"; T=f"calc((297mm - 8in)/2)"
    R=f"calc((210mm + 6in)/2)"; B=f"calc((297mm + 8in)/2)"
    for x in (L,R):
        for y,sgn in ((T,-1),(B,1)):
            top = f"calc({y} - 11mm)" if sgn<0 else f"calc({y} + 4mm)"
            out.append(f'<div class="crop" style="left:calc({x} - .15pt);top:{top};width:.3pt;height:7mm"></div>')
    for y in (T,B):
        for x,sgn in ((L,-1),(R,1)):
            left = f"calc({x} - 11mm)" if sgn<0 else f"calc({x} + 4mm)"
            out.append(f'<div class="crop" style="top:calc({y} - .15pt);left:{left};height:.3pt;width:7mm"></div>')
    return "".join(out)

NUMERALS=["I","II","III","IV","V"]
TITLES=["Calendar","Conditions","Senses & Survival","Actions & Adjudication","Tavern & Trade (bonus)"]
pages=[]
for n,f in enumerate(sorted((HERE/"pages").glob("*.html"))):
    body=f.read_text()
    body=(body.replace("{{WHEEL}}",wheel.svg())
              .replace("{{MOON_FULL}}",moon("full")).replace("{{MOON_NEW}}",moon("new"))
              .replace("{{MOON_FQ}}",moon("fq")).replace("{{MOON_LQ}}",moon("lq")))
    corners="".join(CORNER.format(c=c) for c in ("tl","tr","bl","br"))
    pages.append(f'''<section class="sheet"><div class="bleed"></div><div class="art"><div class="frame"></div>{corners}
<div class="content">{body}</div></div>{crops()}
<div class="cropinfo">Panel {NUMERALS[n]} · {TITLES[n]} — trim to marks (6 × 8 in). Print at 100% / “Actual size”, backgrounds on.</div></section>''')

html=(HERE/"template.html").read_text().replace("{{PAGES}}","\n".join(pages))
(ROOT/"dm-screen-inserts.html").write_text(html.replace("../fonts/","fonts/"))
js=f"""
const {{chromium}}=require('playwright');
(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.emulateMedia({{media:'print'}});
await p.goto('file://{ROOT}/dm-screen-inserts.html');await p.evaluate(()=>document.fonts.ready);

// overflow check
const o=await p.evaluate(()=>[...document.querySelectorAll('.content')].map((c,i)=>{{
  const cols=c.querySelector('.cols'); let over=c.scrollHeight>c.clientHeight+1;
  let colOver=[]; if(cols){{ const cr=cols.getBoundingClientRect(); colOver=[...cols.querySelectorAll('.col')].map(k=>Math.round(cr.bottom-k.lastElementChild.getBoundingClientRect().bottom)); }}
  return {{page:i+1,over,colOver,sh:c.scrollHeight,ch:c.clientHeight}};}}));
console.log(JSON.stringify(o));
await p.pdf({{path:'{ROOT}/dm-screen-inserts.pdf',format:'A4',printBackground:true,preferCSSPageSize:true}});
await b.close();}})();"""
subprocess.run(["node","-e",js],check=True)
