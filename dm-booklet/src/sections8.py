"""Batch 8: cursed trinkets, inns, long-rest risk check; real curio 51-00."""
import content as C
from sections4 import _rows
from sections6 import _tbl

CURIO_REAL_51 = [
 "A stone that vibrates when lies are spoken nearby.", "A ribbon that knots itself overnight.", "A mirror shard reflecting a different sky.",
 "A tiny jar of endlessly swirling mist.", "A spoon that always tastes faintly of honey.", "A signet ring engraved with a scratched-out crest.",
 "A cracked monocle in a velvet case.", "A military medal with no name attached.", "A child's wooden toy sword, worn smooth.",
 "A faded ribbon from an unknown festival.", "A sealed diary missing several pages.", "A rusted dagger etched with initials.",
 "A folded wanted poster with no face drawn.", "A broken holy symbol wrapped in cloth.", "A map fragment burned along the edges.",
 "A jar labelled “invisible bees.”", "A rock with a face painted on it.", "A spoon bent into a perfect spiral.", "A sock filled with lavender.",
 "A tiny empty birdcage with no door.", "A bundle of labelled dust samples.", "A very small door with hinges but no frame.",
 "A perfectly square, egg-shaped stone.", "A scroll containing only the word “maybe.”", "A note reading “this seemed important once.”",
]

CURSED = [
 ("Ring of Melancholic Love", "You constantly remember a romance that never happened."),
 ("Pendant of Quiet Panic", "Your pulse quickens near strangers; you always feel slightly watched."),
 ("Bracelet of False Memories", "Each morning brings one vivid memory that isn't yours."),
 ("Silver Locket of the Last Goodbye", "A portrait of someone you almost recognise but can't name."),
 ("Bootlaces of the Long Walk", "Never tired while travelling, but you can't relax standing still."),
 ("Coin of Reluctant Fortune", "Flips always go your way; something small goes wrong soon after."),
 ("Gloves of Lingering Touch", "Anything you hold feels warm hours later, even stone or steel."),
 ("Charm of the Empty Seat", "People unconsciously avoid sitting next to you."),
 ("Necklace of Distant Thunder", "You faintly hear storms hours before they arrive."),
 ("Spectacles of Unwanted Truth", "Lies occasionally appear as faint cracks in the air."),
 ("Ring of the Borrowed Voice", "Sometimes you speak in someone else's tone or accent."),
 ("Cloak Pin of Slow Time", "Embarrassing moments last much longer than they should."),
 ("Hair Ribbon of Perfect Neatness", "Always tidy, but strands of your hair turn up in strange places."),
 ("Mirror Shard Pendant", "Your reflection smiles a second too late."),
 ("Button of Familiar Strangers", "Random people greet you like an old friend."),
 ("Boot Charm of Echoing Steps", "Your footsteps sometimes repeat a second behind you."),
 ("Ink Ring of Endless Notes", "Anything you write fades into cryptic symbols overnight."),
 ("Glove of Cold Comfort", "Your touch cools fevers but leaves you emotionally numb."),
 ("Key of Uncertain Doors", "Once a day, a locked door feels like it should open for you."),
 ("Belt Buckle of Slight Gravity", "Small objects roll gently toward you on flat surfaces."),
 ("Pendant of Half-Remembered Songs", "You keep humming a melody you can never finish."),
 ("Ring of the Third Name", "Strangers confidently call you by a different name."),
 ("Scarf of Lingering Winter", "Your breath always fogs, even in summer."),
 ("Brooch of Gentle Applause", "Succeed at something trivial and you hear faint clapping."),
 ("Glasses of Lost Letters", "Signs and books sometimes miss one important word."),
 ("Bracelet of the Honest Pulse", "Your heartbeat grows loud whenever you lie."),
 ("Charm of the Slight Delay", "Your shadow moves a fraction of a second behind you."),
 ("Ring of the Second Chance", "Dropped items bounce back to your hand; something else nearby falls instead."),
 ("Thread of Tied Fate", "The string knots itself tighter when danger approaches."),
 ("Pocket Watch of Yesterday", "It always shows the previous hour."),
 ("Feather Brooch of Drifting Thoughts", "You sometimes forget what you were saying mid-sentence."),
 ("Chain of Familiar Scents", "You smell smoke, rain or flowers no one else notices."),
 ("Copper Earring of Static", "Phantom whispers in crowded rooms."),
 ("Ring of the Last Laugh", "Your laughter echoes a moment longer than everyone else's."),
 ("Stone Charm of Quiet Weight", "You feel slightly heavier at night."),
 ("Glove Stitch of Old Scars", "Faded scars briefly reappear when you feel strong emotion."),
 ("Pendant of the Fading Portrait", "Any picture of you slowly blurs over time."),
 ("Ribbon of Gentle Pull", "It tugs subtly toward places you've never visited."),
 ("Coin of Familiar Faces", "Every beggar resembles someone you once knew."),
 ("Charm of the Slight Chill", "Rooms grow colder when you're upset."),
 ("Ring of Restless Sleep", "You never dream, and always wake already tired."),
 ("Compass of Almost North", "It points almost correctly, but never perfectly."),
 ("Lantern Bead of Dim Glow", "It glows faintly in total darkness, even through pockets."),
 ("Thread Bracelet of Tangled Luck", "Small successes lead to larger inconveniences."),
 ("Pendant of Forgotten Promises", "You feel guilty about obligations you can't remember making."),
 ("Ink Charm of Moving Words", "Written text shifts slightly when you aren't looking."),
 ("Ring of Lingering Perfume", "You always smell faintly of someone else's scent."),
 ("Locket of the Closed Eye", "Paintings and statues watch you only when you look away."),
 ("Bracelet of Soft Footing", "Near-silent footsteps, but doors creak loudly when you open them."),
 ("Signet of the Unclaimed Heir", "Several dangerous factions believe this ring's wearer is someone important, and are searching."),
]

INNS = [
 ("The Willow Rest", "Soft branches grow through walls and ceiling; the rustling lulls guests to sleep faster than any lullaby."),
 ("The Half Moon Lodge", "Round windows in every room; moonlight always falls perfectly on each bed, whatever the sky."),
 ("The Quiet Mile", "Sound is muffled inside. Even snoring becomes soft breathing."),
 ("The Amber Hearth", "Golden coals that never cool burn day and night; blankets are always warm."),
 ("The Second Breakfast", "Every guest wakes to a free breakfast already laid out, though no cook is ever seen."),
 ("The Paper Lantern Inn", "Dozens of lanterns float near the ceiling and follow late guests down the halls."),
 ("The Moss &amp; Feather", "Beds stuffed with moss and feathers give most travellers the best sleep of their lives."),
 ("The Open Door", "No room has a lock. Strangely, nothing has ever been stolen."),
 ("The Long Pillow", "Each bed's oversized pillow shapes itself to the sleeper's head."),
 ("The Rainroof House", "Rain runs over the glass roof like soft music; guests sit awake just listening."),
 ("The Night Ledger", "The guestbook already holds every visitor's name, and tomorrow's departure time."),
 ("The Lantern Watch", "The innkeeper carves wooden animals all night and greets every late arrival by name."),
 ("The Stone Step Inn", "Shoes off at the door: the heated stone floors soothe bare feet."),
 ("The Keyless Hall", "No room numbers or keys, yet every guest knows which door is theirs."),
 ("The Ink &amp; Quill", "Fresh paper and ink by each bed. Many guests wake to notes they don't remember writing."),
 ("The Three Blankets", "Three blankets of different weights; one always feels exactly right."),
 ("The Hollow Beam", "Wind whistles through the roof beams like distant singing."),
 ("The Candle That Never Shortens", "One candle per room burns all night and never shrinks. Staff say it's been the same candle for years."),
 ("The Lantern Below", "Soft lights glow beneath the floorboards like stars, guiding night walks."),
 ("The Returning Rest", "Travellers often realise they've stayed here before, even when sure it's their first visit."),
]

FACTORS = [("Shelter", "Open ground", "Partial cover", "Protected"), ("Visibility", "Easily spotted", "Some cover", "Well hidden"),
           ("Threat level", "Active danger", "Possible threats", "No known danger"), ("Preparation", "None", "Basic", "Well secured"),
           ("Environment", "Dangerous", "Manageable", "Favourable")]
NIGHT = [("Strange noises", "Footsteps, whispers or movement beyond the firelight."), ("Weather shift", "Heavy rain, strong winds or falling temperatures threaten the camp."),
         ("Unwanted visitor", "A traveller, animal or curious creature approaches."), ("Missing supplies", "Something tries to steal food, gear or valuables."),
         ("Hostile presence", "A dangerous creature scouts or approaches the camp."), ("Immediate danger", "A nearby threat demands urgent action.")]


def cursed(h2):
    tiers = ["01–26 · Subtle Curses &amp; Emotional Weight", "27–50 · Familiar Feelings &amp; Wrong Comforts",
             "51–76 · Lingering Effects &amp; Quiet Consequences", "77–00 · Trinkets Worth Fighting Over"]
    out = [h2("d100 Cursed Trinkets", "sec:cursed", "Cursed items; Trinkets; Curses", C.CREDIT_EA),
           '<p class="muted kwn"><i>Small items, soft curses, long consequences. The most dangerous magic doesn\'t hurt: it settles in.</i></p>',
           '<div class="tblhead kwn" data-tblhead="curse"><span class="n">d100</span><span>Trinket</span></div>']
    starts = {0: 0, 13: 1, 25: 2, 38: 3}
    for i, (t, d) in enumerate(CURSED):
        if i in starts:
            out.append(f'<div class="tier kwn">{tiers[starts[i]]}</div>')
        lo, hi = 2 * i + 1, 2 * i + 2
        n = f"{lo:02d}–{hi:02d}" if hi < 100 else "99–00"
        out.append(f'<div class="row{" odd" if i % 2 == 0 else ""}" data-tbl="curse"><span class="n">{n}</span><span><span class="t">{t}.</span> {d}</span></div>')
    return out


def inns(h2):
    return ([h2("d20 Inns Worth Remembering", "sec:inns", "Inns; Taverns; Lodging", C.CREDIT_EA),
             '<p class="muted kwn"><i>You don\'t just spend the night here. The safest places are often the strangest.</i></p>']
            + _rows("inn", "Inn", "d20", INNS, tiers=["1–10 · Quiet, Comforting &amp; Gently Unsettling", "11–20 · Places That Watch You Sleep"], per=1))


def rest_check(h2):
    return [h2("The Long Rest Risk Check", "sec:restrisk", "Long rest, risk; Camping; Watch duty", C.CREDIT_EA),
            '<p class="kwn">Parties plan where to travel but rarely where to sleep. Make campsite choice part of the adventure: '
            'the goal isn\'t to punish resting, it\'s to reward thoughtful choices.</p>',
            '<h3 class="kwn">1. Score the Camp (0–10)</h3><p class="kwn">Rate each factor 0–2 from the description and the party\'s '
            'actual precautions, no checks needed, then add them up.</p>',
            _tbl(["Factor", "0", "1", "2"], [(f"<b>{a}</b>", b, c, d) for a, b, c, d in FACTORS], "crisis"),
            '<h3 class="kwn">2. Roll 1d20 Once per Long Rest</h3>',
            _tbl(["Score", "Status", "Event on"], [("<b>8–10</b>", "Safe", "No roll"), ("<b>5–7</b>", "Exposed", "1–2"),
                                                  ("<b>3–4</b>", "Dangerous", "1–5"), ("<b>0–2</b>", "Critical", "1–10")], "crisis"),
            '<h3 class="kwn">Improving the Camp</h3>',
            _tbl(["Precaution", "Benefit"], [("Camouflage", "+1 Visibility"), ("Build a shelter", "+1 Shelter"), ("Set a watch", "+1 Preparation"),
                                             ("Cast <i>Alarm</i>", "+1 Preparation"), ("Scout the area", "May improve Threat level"),
                                             ("Find better ground", "May improve Environment")], "crisis"),
            '<p class="kwn">Each factor caps at 2; some precautions cost time, resources or a check. <b>Watch duty:</b> if an event occurs, '
            'compare the watcher\'s Passive Perception to DC 10 (easy), 13 (moderate) or 16 (hard) for advance warning.</p>',
            '<h3 class="kwn">3. What Happens in the Night?</h3>',
            _tbl(["d6", "Event", "What happens"], [(i + 1, f"<b>{a}</b>", b) for i, (a, b) in enumerate(NIGHT)], "d4"),
            '<div class="box">Not every event needs to become a fight. A wolf retreats when spotted, a thief flees when challenged, '
            'a storm forces the party to shore up the shelter. Let players respond before you decide the consequences.</div>']
