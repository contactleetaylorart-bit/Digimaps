"""Batch 3: villain questions, settlement crises, making the world matter."""
import content as C

VILLAIN_QUESTIONS = [
 ("What do they want badly enough to hurt people for it?", "Not just power. What are they actually trying to change, protect or obtain?"),
 ("Why do they believe they're right?", "The best villains rarely see themselves as the villain. What makes their actions feel justified to them?"),
 ("What do they do that the party can't ignore?", "Destroying the world is distant. Threatening an ally, taking something important or ruining the party's plans is personal."),
 ("Who benefits if they succeed?", "Someone should want them to win. Who supports the villain, and what are they getting in return?"),
 ("What line will they refuse to cross?", "Give them one boundary: something they will never sacrifice, destroy or become."),
 ("What do they know about the party?", "Their allies, goals, fears and mistakes. What could the villain use against them?"),
 ("How can they hurt the party without attacking them?", "Take their reputation. Turn an ally. Block a resource. Hit something their HP can't protect."),
 ("What makes them dangerous besides their stat block?", "Political influence, money, blackmail, a loyal faction. Killing them shouldn't automatically solve everything."),
 ("What can the party take that actually hurts them?", "Their lieutenant, influence, secret or source of power. Let the players hurt them back."),
 ("What will make the final confrontation personal?", "Not “finally, we found the villain” but “after everything they did, we finally get to face them.”"),
]

CRISIS = [  # settlement, detection, response, escalation, what players see
 ("Hamlet",   "Witnesses, rumours, panic",       "Hunters, local heroes, everyone reacts", "Evacuation, abandon homes, flee",       "Fear, confusion, desperate decisions"),
 ("Village",  "Bells, messengers, militia alerts","Volunteers gather, militia mobilises",   "Barricades, defensive lines, protect supplies", "Volunteers gathering, defences forming"),
 ("Town",     "Patrols, guard reports",          "Guards organise, gates controlled",      "Reinforcements arrive, districts secured","Guards taking control, orders given"),
 ("City",     "Watchtowers, signal systems",     "Coordinated response, command structure","Lockdowns, reserves deployed",           "Streets changing within minutes"),
 ("Fortress city","Multiple warning systems",    "Immediate military response",            "Strategic defence, city-wide mobilisation","A crisis plan already in motion"),
]
COMPLICATIONS = [
 "A fire breaks out nearby. People abandon the fight to save homes and businesses.",
 "Conflicting orders spread. Groups respond differently and organised defence stalls.",
 "A frightened crowd blocks a major street, slowing guards and reinforcements.",
 "A leader, priest, merchant or noble is trapped, and several groups demand an immediate rescue.",
 "A false rumour of a second attack sends part of the defence the wrong way.",
 "Returning travellers, hunters or a road patrol arrive and join the defence.",
 "Criminals exploit the chaos: shops looted, homes broken into, old rivalries turn violent.",
 "A gate, bridge or key road is blocked, cutting off escape and forcing people into danger.",
 "Civilians refuse to evacuate while family, livestock or valuables remain inside.",
 "Food stores, water, stables or defensive equipment will be lost unless someone intervenes.",
 "Reinforcements arrive, but their goals don't fully align with the settlement's leaders.",
 "The threat was a distraction. Something far more important is happening elsewhere.",
]
AFTERMATH = [("Heavy losses","Fear of outsiders"),("Heroic defence","Increased reputation"),("Failed leadership","Political unrest"),
             ("Property damage","Higher taxes"),("Missing citizens","New quest hooks"),("Destroyed district","Permanent changes")]

WORLD_TIPS = [
 ("Tie lore to decisions", "Information is forgettable. Choices are not.",
  "Don't just say “the empire fell 600 years ago.” Make it matter: the bridge is broken because the empire fell; the road is unsafe because nobody patrols it; the old laws still decide who owns this land. Lore gets interesting when players have to <b>act</b> on it."),
 ("Show the world through consequences", "Players trust what they witness.",
  "Don't say “this city is corrupt.” Show guards taking bribes, merchants hiding their coin, witnesses refusing to speak, nobles walking past starving families. The world feels real when it has visible damage."),
 ("Hide lore inside places", "Let curiosity do the work.",
  "Put your history into ruined statues, burned temples, abandoned homes, old battlefield scars and names scratched off monuments. Players remember what they <i>discover</i>, not what you <i>explain</i>."),
 ("Make the world react back", "A living world should remember.",
  "When players act, something changes. Villages tell stories. Enemies seek revenge. Prices rise. Rumours spread. Doors open or close. The world becomes real when it pushes back."),
]


def qlist(items):
    return [f'<div class="q"><div class="num">{n}</div><div><div class="qt">{q}</div>{a}</div></div>'
            for n, (q, a) in enumerate(items, 1)]


def villain_questions(h2):
    return ([h2("Ten Questions to Build a Villain", "sec:vq", "Villain design", C.CREDIT_EA),
             '<p class="muted kwn"><i>Make them personal, not just powerful. A good villain doesn\'t need to be the strongest creature in the campaign.</i></p>']
            + qlist(VILLAIN_QUESTIONS))


def crisis(h2):
    rows = "".join(f'<tr><td><b>{s}</b></td><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for s, a, b, c, _ in CRISIS)
    sees = "".join(f'<tr><td><b>{s}</b></td><td>{e}</td></tr>' for s, *_, e in CRISIS)
    comp = "".join(f'<tr><td>{n}</td><td>{t}</td></tr>' for n, t in enumerate(COMPLICATIONS, 1))
    aft = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a, b in AFTERMATH)
    return [
     '<div class="pagebreak"></div>',
     h2("Give Your City a Turn", "sec:crisis", "Settlement crises; Crisis response; City under attack", C.CREDIT_EA),
     '<p class="kwn">Stop making the party the only response to danger. The threat may be the same (a goblin raid, a dragon, '
     'a fire in the market) but a hamlet, village and city rarely react the same way. Small settlements react '
     '<b>emotionally</b>; larger ones react <b>structurally</b>.</p>',
     '<h3 class="kwn">Crisis Response</h3><p class="muted kwn"><i>Move left to right as the crisis develops.</i></p>',
     f'<table class="crisis"><thead><tr><th>Settlement</th><th>1. Detection</th><th>2. Response</th><th>3. Escalation</th></tr></thead><tbody>{rows}</tbody></table>',
     '<h3 class="kwn">What the Players See</h3><p class="kwn">Players don\'t see population numbers. They see <b>reactions</b>: '
     'who runs, who takes charge, who hides, who fights. The settlement acts around them instead of waiting to be saved.</p>',
     f'<table><thead><tr><th>Settlement</th><th>On the street</th></tr></thead><tbody>{sees}</tbody></table>',
     '<h3 class="kwn">Crisis Complications</h3><p class="muted kwn"><i>Roll or choose when the settlement comes under pressure. Scale the intensity to its size.</i></p>',
     f'<table class="d4"><thead><tr><th>d12</th><th>Complication</th></tr></thead><tbody>{comp}</tbody></table>',
     '<h3 class="kwn">After the Attack</h3><p class="kwn">Most attacks last minutes; the consequences last years. '
     'The attack ending is often where the interesting part begins.</p>',
     f'<table><thead><tr><th>Result</th><th>Long-term consequence</th></tr></thead><tbody>{aft}</tbody></table>',
     '<div class="box promise"><i>“The encounter ends. The settlement still remembers.”</i></div>',
    ]


def world(h2):
    out = [h2("Make Players Care About Your World", "sec:world", "Worldbuilding; Lore", C.CREDIT_EA),
           '<p class="muted kwn"><i>Players don\'t care about your world until it affects their choices. '
           'Most DMs don\'t have a worldbuilding problem; they have a presentation problem.</i></p>']
    for n, (t, tag, body) in enumerate(WORLD_TIPS, 1):
        out.append(f'<div class="q"><div class="num">{n}</div><div><div class="qt">{t}</div>'
                   f'<div class="muted"><i>{tag}</i></div>{body}</div></div>')
    return out
