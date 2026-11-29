"""Batch 2 sections: dungeon temptations, governments, devil's bargains."""
import content as C


def temptations(h2):
    out = [h2("d100 Dungeon Temptations", "sec:tempt", "Temptations; Dungeon temptations; Traps", C.CREDIT_EA),
           '<p class="muted kwn"><i>Because “don\'t touch that” never works. Each entry is the thing they see, '
           'then what happens when someone touches it.</i></p>',
           '<div class="tblhead kwn" data-tblhead="tempt"><span class="n">d100</span><span>Temptation</span></div>']
    tiers = dict(C.TEMPTATION_TIERS)
    for n, (t, d) in enumerate(C.TEMPTATIONS, 1):
        if n in tiers:
            hi = "00" if n == 81 else f"{n + 19:02d}"
            out.append(f'<div class="tier kwn">{n:02d}–{hi} · {tiers[n]}</div>')
        num = "00" if n == 100 else f"{n:02d}"
        out.append(f'<div class="row{" odd" if n % 2 else ""}" data-tbl="tempt"><span class="n">{num}</span>'
                   f'<span><span class="t">{t}.</span> {d}</span></div>')
    return out


def realm(h2):
    out = [h2("What Makes a Government?", "sec:gov", "Government; Politics", C.CREDIT_EA),
           '<p class="kwn">A government is more than who wears the crown. Two monarchies can work completely '
           'differently. A useful government answers four questions:</p>']
    for n, (q, a) in enumerate(C.GOV_QUESTIONS, 1):
        out.append(f'<div class="q"><div class="num">{n}</div><div><div class="qt">{q}</div>{a}</div></div>')
    out.append('<div class="box"><i>Government decides how the system works. '
               'Factions decide who competes inside it.</i></div>')
    for i, g in enumerate(C.GOVERNMENTS):
        anchor = ' data-anchor="sec:govtypes"' if i == 0 else ''
        out.append(f'<h2 class="kwn"{anchor} data-index="{g["name"]}; Government, {g["name"].lower()}">{g["name"]}</h2>')
        out.append(f'<p class="kwn tagline"><i>{g["tag"]}</i></p>')
        for h, t in g["notes"]:
            out.append(f'<p><b class="red">{h}.</b> {t}</p>')
        if g["d4"]:
            lab, rows = g["d4"]
            body = "".join(f'<tr><td>{k + 1}</td><td>{x}</td></tr>' for k, x in enumerate(rows))
            out.append(f'<table class="d4"><thead><tr><th>d4</th><th>{lab}</th></tr></thead><tbody>{body}</tbody></table>')
    return out


def _d20(tid, label, rows):
    out = [f'<div class="tblhead kwn" data-tblhead="{tid}"><span class="n">d20</span><span>{label}</span></div>']
    for n, (t, d) in enumerate(rows, 1):
        out.append(f'<div class="row{" odd" if n % 2 else ""}" data-tbl="{tid}"><span class="n">{n}</span>'
                   f'<span><span class="t">{t},</span> {d}</span></div>')
    return out


def villains(h2):
    box = ('<div class="box kwn"><h3>Running a Bargain</h3>Roll or choose an <b>offer</b>, then a <b>price</b>. '
           'A devil deal works best when the choice is genuinely hard: the price should hurt, but not so much that '
           'refusing is obvious. Pick something the character might truly be willing to sacrifice, and honour the '
           'exact wording on both sides.</div>')
    return ([h2("Deals with the Devil", "sec:devil", "Devil deals; Bargains; Patrons", C.CREDIT_EA), box]
            + _d20("offer", "The Offer", C.DEVIL_OFFERS)
            + ['<div style="height:6pt"></div>']
            + _d20("price", "The Price", C.DEVIL_PRICES))
