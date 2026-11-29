"""Build the DM booklet: python3 src/build.py -> dm-booklet.html + dm-booklet.pdf (A4)."""
import pathlib, subprocess, json
import content as C
import sections2 as S2
import sections3 as S3

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
TITLE = "The Improviser's Almanac"

CHAPTERS = [  # key, tab label, title, colour
 ("table",   "At the Table",   "At the Table",          "#7a200d"),
 ("names",   "Names",          "Names & Faces",         "#1f5c5c"),
 ("city",    "City & Town",    "City & Town",           "#4a6223"),
 ("dungeon", "Dungeons",       "Dungeons & Graveyards", "#5a2d6b"),
 ("camp",    "Camp & Rest",    "Camp & Rest",           "#263a6b"),
 ("realm",   "Realms & Rule",  "Realms & Rule",         "#8a5a14"),
 ("villain", "Villains",       "Villains & Bargains",   "#3a3a3a"),
]
CH = {k: (i, tab, title, col) for i, (k, tab, title, col) in enumerate(CHAPTERS)}

def chapter(key, opener_intro, blocks, mode="two"):
    i, tab, title, col = CH[key]
    return (f'<div class="chapter" data-title="{title}" data-tab="{tab}" data-tab-index="{i}" data-tab-color="{col}" data-mode="{mode}">'
            f'<div class="opener" data-anchor="ch:{key}"><h1>{title.replace("&","&amp;")}</h1>'
            f'<div class="intro">{opener_intro}</div><div class="bar" style="background:{col}"></div></div>'
            + "".join(blocks) + '</div>')

def raw(html, page_class="", title=""):
    return (f'<div class="chapter" data-mode="raw" data-title="{title}" data-page-class="{page_class}">'
            f'<div class="raw-page" style="height:100%">{html}</div></div>')

def h2(text, anchor, index=None, credit=None):
    idx = f' data-index="{index}"' if index else ''
    cr = f'<div class="credit">{credit}</div>' if credit else ''
    return f'<h2 class="kwn" data-anchor="{anchor}"{idx}>{text}</h2>' + (f'<div class="kwn">{cr}</div>' if cr else '')

def d100(tid, label, rows, titled=True):
    out = [f'<div class="tblhead kwn" data-tblhead="{tid}"><span class="n">d100</span><span>{label}</span></div>']
    for n, r in enumerate(rows):
        lo, hi = 2*n+1, 2*n+2
        rng = f"{lo:02d}–{hi:02d}" if hi < 100 else "99–00"
        if titled:
            t, d = r
            body = f'<span class="t">{t}.</span> {d}'
        else:
            body = r
        out.append(f'<div class="row{" odd" if n%2==0 else ""}{"" if titled else " short"}" data-tbl="{tid}">'
                   f'<span class="n">{rng}</span><span>{body}</span></div>')
    return out

# ------------------------------------------------------------------ cover / contents
D20 = ('<svg class="d20" width="62mm" height="62mm" viewBox="-50 -50 100 100">'
       '<polygon points="0,-46 40,-23 40,23 0,46 -40,23 -40,-23" fill="#e9dbb6" stroke="#58180d" stroke-width="2"/>'
       '<polygon points="0,-28 24,14 -24,14" fill="#f5ecd4" stroke="#58180d" stroke-width="1.6"/>'
       '<g stroke="#58180d" stroke-width="1.2" fill="none">'
       '<path d="M0,-46 L0,-28 M0,-28 L-40,-23 M0,-28 L40,-23 M24,14 L40,-23 M24,14 L40,23 M24,14 L0,46 M-24,14 L0,46 M-24,14 L-40,23 M-24,14 L-40,-23"/></g>'
       '<text x="0" y="6" text-anchor="middle" font-family="Alegreya SC" font-weight="800" font-size="19" fill="#7a200d">20</text></svg>')

cover = raw(f'''<div class="inner">
<div class="kicker">A DUNGEON MASTER'S COMPANION</div>
<div class="title">{TITLE.replace("'", "&rsquo;")}</div>
<div class="orn"></div>
<div class="sub" style="margin-top:5mm">Random tables, design prompts and table rules for running the game on your feet</div>
{D20}
<div class="sub" style="font-size:12pt">Volume I</div>
<div class="bottom"><b>Free to share, not for sale.</b><br>Tables are credited to their creators. See the back page.</div>
</div>''', "cover nofoot")

toc_lines = []
SECTIONS = {
 "table":   [("House Rules & Table Guidelines", "sec:house")],
 "names":   [("Building a Name", "sec:howto"), ("Dwarven Names", "sec:Dwarven"), ("Elven Names", "sec:Elven"),
             ("Human Names", "sec:Human"), ("Draconic Names", "sec:Draconic")],
 "city":    [("d100 Random City Encounters", "sec:city"), ("Give Your City a Turn", "sec:crisis")],
 "dungeon": [("Ten Questions to Build a Dungeon", "sec:dq"), ("d100 Dungeon Temptations", "sec:tempt"), ("d100 Graveyard Discoveries", "sec:grave")],
 "camp":    [("d100 Long-Rest Nightmares", "sec:night")],
 "realm":   [("Make Players Care About Your World", "sec:world"), ("What Makes a Government?", "sec:gov"), ("Six Kinds of Rule", "sec:govtypes")],
 "villain": [("Ten Questions to Build a Villain", "sec:vq"), ("Deals with the Devil", "sec:devil")],
}
for k, tab, title, col in CHAPTERS:
    toc_lines.append(f'<div class="ch"><span class="sw" style="background:{col}"></span><span>{title.replace("&","&amp;")}</span>'
                     f'<span class="dots"></span><span class="pg" data-ref="ch:{k}"></span></div>')
    for t, a in SECTIONS[k]:
        toc_lines.append(f'<div class="ln"><span>{t.replace("&","&amp;")}</span><span class="dots"></span><span class="pg" data-ref="{a}"></span></div>')
contents = raw(f'''<h1>Contents</h1><div class="bar" style="height:3pt;background:var(--red);margin:5pt 0 6mm;border-radius:2pt"></div>
<div class="toc">{"".join(toc_lines)}
<div class="ch"><span class="sw" style="background:var(--gold2)"></span><span>Index &amp; Credits</span><span class="dots"></span><span class="pg" data-ref="ch:index"></span></div></div>
<div class="box" style="margin-top:10mm"><h3>Using this Almanac</h3>
Each chapter has a coloured tab on the page edge so you can flip to it mid-session. Rolling tables give a result for every number:
for a <b>d100</b> table, roll percentile dice; each entry covers two numbers. Treat every result as a prompt, not a script.
Change it, combine two, or ignore it if the table is already having fun.</div>''', "", "Contents")

# ------------------------------------------------------------------ At the Table
def rule(head, text, raw_note=None, index=None):
    idx = f' data-index="{index}"' if index else ''
    rn = f' <span class="raw">({raw_note})</span>' if raw_note else ''
    return f'<div class="rule"{idx}><span class="rh">{head}.</span> {text}{rn}</div>'

table_blocks = [
 h2("House Rules &amp; Table Guidelines", "sec:house", "House rules"),
 '<p class="muted"><i>Read aloud at session zero, or pass it round the table. Rules marked with the 2024 baseline show what the book says, so players know where we differ.</i></p>',
 '<h3 class="kwn">The Table</h3>',
 rule("Safety first", "We use <b>lines &amp; veils</b> and an <b>X-card</b>. Anyone can tap the card or say “pause” at any time, no explanation needed, and we move on.", index="Safety tools; X-card; Lines & veils"),
 rule("Spotlight", "Everyone gets their moment. If you've had a big scene, help set up someone else's."),
 rule("Phones", "Face-down unless you're using them for your character sheet, dice or rules."),
 rule("Rulings", "The DM makes a call to keep the game moving. If you disagree, we look it up together <b>after</b> the session, and the right answer applies from then on.", index="Rulings & disputes"),
 rule("Time", "We start on time. If you miss a session, your character fades into the background and catches up off-screen. They earn the same XP and treasure.", index="Absences"),
 '<h3 class="kwn">Dice</h3>',
 rule("Roll in the open", "Roll in the tray where the table can see. A die that leaves the tray or lands tilted is rerolled.", index="Dice etiquette"),
 rule("Critical hits", "On a natural 20 attack, <b>roll your damage dice as normal and add the maximum of those dice</b> on top, then modifiers.",
      "2024 baseline: roll the damage dice twice", "Critical hits; Natural 20s"),
 rule("Natural 1 on an attack", "Always a miss. The DM may add a harmless, flavourful mishap, but you never hit an ally or drop your weapon.",
      "2024 baseline: automatic miss", "Natural 1s; Fumbles"),
 rule("Natural 20 or 1 on a check or save", "Just a very good or very bad roll. Impossible stays impossible. A natural 20 always earns some extra flourish.",
      "2024 baseline: no automatic success or failure", "Natural 20s; Natural 1s"),
 rule("Death saves", "Rolled in the open. The tension is shared.", index="Death saves"),
 '<h3 class="kwn">Play</h3>',
 rule("Potions", "Drinking or feeding someone a potion is a <b>Bonus Action</b>.", "2024 baseline for Potions of Healing", "Potions"),
 rule("Heroic Inspiration", "Awarded for great roleplay, clever ideas and making the table laugh. You can give yours to another player.", index="Heroic Inspiration"),
 rule("Character creation", "2024 Player's Handbook. Ability scores by <b>standard array</b> or <b>point buy</b>. Run any other book's options past the DM first.", index="Character creation"),
 rule("Encumbrance", "We don't track weight unless you're hauling something absurd.", index="Encumbrance"),
 '<div class="box promise"><h3>Our Table Promise</h3>Be kind, be curious, and make your companions look good.<br>The story belongs to all of us.</div>',
]

# ------------------------------------------------------------------ Names
def race_block(name, d):
    rows = "".join(
        f'<tr><td>{i+1}</td><td class="syl">{d["start"][i]}</td><td class="syl">-{d["mid"][i]}-</td><td class="syl">-{d["end"][i]}</td>'
        f'<td class="syl sep">{d["fam1"][i]}</td><td class="syl">{d["fam2"][i].lower()}</td></tr>' for i in range(12))
    return (f'<div class="race" data-anchor="sec:{name}" data-index="Names, {name.lower()}"><h2>{name} Names</h2><div class="blurb">{d["blurb"]}</div>'
            f'<table class="nameTbl"><thead><tr><th>d12</th><th>Start</th><th>Middle</th><th>End</th><th class="sep">Family I</th><th>Family II</th></tr></thead>'
            f'<tbody>{rows}</tbody></table><div class="ex"><b>e.g.</b> {d["examples"]}</div></div>')

names_blocks = [
 f'''<div data-anchor="sec:howto" data-index="Names, building; NPC names"><h2>Building a Name</h2>
<div class="howto"><div>
<p><b>1. Roll a d6 for length.</b></p>
<table class="lenTbl"><tbody>
<tr><td>1–3</td><td>Two syllables: <b>Start + End</b></td></tr>
<tr><td>4–5</td><td>Three: <b>Start + Middle + End</b></td></tr>
<tr><td>6</td><td>Four: <b>Start + Middle + Middle + End</b></td></tr></tbody></table>
</div><div>
<p><b>2. Roll a d12 for each syllable</b> on the culture's table.</p>
<p><b>3. Smooth it out.</b> Drop or double a letter, or add an apostrophe or hyphen until it sounds right said aloud.</p>
<p><b>4. Family name?</b> Roll d12 on each Family column and join them. Mix two cultures' tables for characters of mixed heritage.</p>
</div></div></div>''',
] + [race_block(n, d) for n, d in C.NAMES.items()]
# keep two cultures per page
names_blocks.insert(3, '<div class="pagebreak"></div>')

# ------------------------------------------------------------------ City
city_blocks = [h2("d100 Random City Encounters", "sec:city", "City encounters; Encounters, city", C.CREDIT_EA)] + d100("city", "Encounter", C.CITY_ENCOUNTERS) + S3.crisis(h2)

# ------------------------------------------------------------------ Dungeons
dq = [h2("Ten Questions to Build a Dungeon", "sec:dq", "Dungeon design", C.CREDIT_EA),
      '<p class="muted kwn"><i>Answer these before you draw a single corridor. A dungeon is memorable when the players actually <b>want</b> to explore it.</i></p>']
for n, (q, a) in enumerate(C.DUNGEON_QUESTIONS, 1):
    dq.append(f'<div class="q"><div class="num">{n}</div><div><div class="qt">{q}</div>{a}</div></div>')
grave = [h2("d100 Graveyard Discoveries", "sec:grave", "Graveyard discoveries; Discoveries, graveyard", C.CREDIT_EA),
         '<p class="muted kwn"><i>Some are forgotten. Others are waiting to be found.</i></p>'] + d100("grave", "Discovery", C.GRAVEYARD, titled=False)
dungeon_blocks = dq + S2.temptations(h2) + grave

# ------------------------------------------------------------------ Camp
camp_blocks = [h2("d100 Long-Rest Nightmares", "sec:night", "Nightmares; Long rest, nightmares", C.CREDIT_EA),
 '''<div class="box kwn"><h3>Running a Nightmare</h3>Roll in secret and pass the player a note, or describe it quietly.
Then ask: <i>how does your character wake?</i> Nightmares are flavour, not a penalty, unless you choose otherwise.
Several entries touch on death, loss and body horror, so check your table's lines &amp; veils first.</div>'''] + d100("night", "Nightmare", C.NIGHTMARES)

# ------------------------------------------------------------------ Index & credits
index_page = raw('''<h1 data-anchor="ch:index">Index</h1><div class="bar" style="height:3pt;background:var(--gold2);margin:5pt 0 5mm;border-radius:2pt"></div>
<div style="columns:2;column-gap:7mm" id="index-list"></div>
<div class="box" style="margin-top:8mm"><h3>Credits</h3>
<b>Random City Encounters, Dungeon Temptations, Graveyard Discoveries, Long-Rest Nightmares, the Ten Questions to Build a Dungeon, the Government Types cheat sheet, Deals with the Devil, Ten Questions to Build a Villain, Give Your City a Turn and Make Players Care About Your World</b> are adapted and condensed
from posts by <b>@dnd_elementalawakening</b> on Instagram. Follow them for the full originals and much more.<br>
<b>Name syllable tables and house rules</b> are original to this almanac.<br>
Rules references follow the 2024 <i>Player's Handbook</i>. Set in Alegreya &amp; Alegreya Sans (SIL Open Font License).<br>
<i>A free tool for fellow Dungeon Masters. Please don't sell it.</i></div>''', "", "Index & Credits")

src = "".join([
  cover, contents,
  chapter("table", "How we play: the agreements that keep the game fun, fair and moving.", table_blocks),
  chapter("names", "Roll a name in seconds. Syllables are grouped by culture, so every name sounds like it belongs to its people.", names_blocks, mode="one"),
  chapter("city", "Your party enters a city. Now what? Roll when the streets need to feel alive, or when the players are between leads.", city_blocks),
  chapter("dungeon", "Design prompts for delves worth exploring, and strange things to find among the dead.", dungeon_blocks),
  chapter("camp", "The party closes its eyes. Something is waiting for them.", camp_blocks),
  chapter("realm", "Kingdoms, councils and thrones: who holds power, and who is quietly waiting to take it.", S3.world(h2) + S2.realm(h2)),
  chapter("villain", "Antagonists with teeth, and offers too good to refuse.", S3.villain_questions(h2) + S2.villains(h2)),
  index_page,
])

CORNER = ('<svg class="corner {c}" viewBox="0 0 40 40"><path d="M3,37 L3,3 L37,3" fill="none" stroke="#58180d" stroke-width="2.2"/>'
          '<path d="M8,30 Q8,8 30,8" fill="none" stroke="#9c7a3c" stroke-width="1"/>'
          '<rect x="0" y="0" width="9" height="9" transform="translate(3,3) rotate(45) translate(-4.5,-4.5)" fill="#c9ad6a" stroke="#58180d" stroke-width="1.2"/></svg>')
page_tpl = ('<template id="page-tpl"><section class="page"><div class="frame"></div>'
            + "".join(CORNER.format(c=c) for c in ("tl", "tr", "bl", "br"))
            + '<div class="tab"><span></span></div><div class="body"><div class="cols"><div class="col"></div><div class="col"></div></div></div>'
              '<div class="foot"><span class="l"></span><span class="pn"></span><span class="r"></span></div></section></template>')

html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{TITLE}</title>
<link rel="stylesheet" href="../dm-screen/fonts/fonts.css"><style>{(HERE/"style.css").read_text()}</style></head>
<body><div id="pages"></div><div id="src">{src}</div>{page_tpl}
<script>document.fonts.ready.then(()=>{{ {(HERE/"paginate.js").read_text()} }});</script></body></html>'''
(ROOT/"dm-booklet.html").write_text(html)

js = f"""
const {{chromium}}=require('playwright');
(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.emulateMedia({{media:'print'}});
await p.goto('file://{ROOT}/dm-booklet.html');await p.waitForFunction(()=>window.__paginated);
console.log(JSON.stringify(await p.evaluate(()=>window.__paginated)));
await p.pdf({{path:'{ROOT}/dm-booklet.pdf',format:'A4',printBackground:true,preferCSSPageSize:true}});
await b.close();}})();"""
subprocess.run(["node", "-e", js], check=True)
