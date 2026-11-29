"""Batch 4: underground effects, potions, ritual ingredients, hidden caves, safe houses."""
import content as C

UNDERGROUND = [  # (tier label, [(title, effect) x10])
 ("Stone &amp; Collapse", [
  ("Sudden Cave-In", "The ceiling gives way. Creatures beneath: <b>DC 14 Dex save</b> or <b>3d6 bludgeoning</b> and Prone. The way back is blocked."),
  ("Falling Debris", "Stone rains down for <b>1d4 rounds</b>. Moving faster than half speed: <b>DC 12 Dex save</b> or <b>1d6 bludgeoning</b> and Prone."),
  ("Collapsing Tunnel", "Cracks race across the ceiling. The party has <b>2 rounds</b> to get clear before it seals, possibly splitting the group."),
  ("Fracturing Stone Bridge", "Each creature crossing makes a <b>DC 13 Acrobatics</b> check. After <b>2 total failures</b> the rest of the bridge falls."),
  ("Hidden Sinkhole", "Stone breaks beneath one creature: <b>DC 14 Dex save</b> or fall <b>2d10 ft</b> into a lower cavern, and perhaps a new route."),
  ("Unstable Ledge", "The path crumbles. Crossing needs <b>DC 13 Acrobatics</b>; on a failure, drop a carried item or slip toward the edge."),
  ("Rockslide", "Loose stone sweeps the passage: <b>DC 15 Str save</b> or <b>2d6 bludgeoning</b>, Prone, pushed <b>20 ft</b>."),
  ("Shifting Stone", "Huge slabs grind. One known route closes, but a narrow buried passage is exposed."),
  ("Cracking Floor", "Running, jumping or Thunder damage here makes sections of floor drop into the cavern below."),
  ("Deep Aftershock", "The cave shakes for <b>1 minute</b>: Difficult Terrain, Disadvantage on Dex checks and Concentration saves."),
 ]),
 ("Water &amp; Air", [
  ("Flash Flood", "A distant roar, then water: <b>DC 14 Str save</b> or swept <b>30 ft</b> downstream and Prone."),
  ("Rising Water", "Water pours in. After <b>1d6 minutes</b> the floor is under; <b>1d6 minutes</b> later, swim or find high ground."),
  ("River Surge", "A calm river turns violent. For <b>1d4 hours</b>, DCs to swim, cross or navigate it rise by <b>5</b>."),
  ("Bursting Aquifer", "A wall bursts. Within 15 ft: <b>DC 13 Str save</b> or <b>1d6 bludgeoning</b> and pushed <b>15 ft</b>."),
  ("Draining Chamber", "Water vanishes through cracks, revealing a sunken stair, tunnel, corpse or ancient ruin."),
  ("Subterranean Whirlpool", "A flooded passage spins. Swimmers: <b>DC 14 Athletics</b> or dragged <b>20 ft</b> toward a fissure."),
  ("Freezing Runoff", "Icy water floods the route. Wading over <b>10 minutes</b>: <b>DC 12 Con save</b> or gain <b>1 Exhaustion</b>."),
  ("Toxic Gas Pocket", "Stale gas escapes: <b>DC 14 Con save</b> or Poisoned for <b>10 minutes</b>. Open flames gutter."),
  ("Low Oxygen", "Flames shrink, breathing is hard. After <b>10 minutes</b> of exertion: <b>DC 12 Con save</b> or <b>1 Exhaustion</b>."),
  ("Fresh Air Current", "A cool breeze in a sealed cavern. Following it gives Advantage on the next Survival check to find a way out."),
 ]),
 ("Fungus &amp; Minerals", [
  ("Fungal Spore Cloud", "Disturbed mushrooms release spores: <b>DC 13 Con save</b> or Poisoned for <b>1 hour</b>. The cloud lingers 10 minutes."),
  ("Hallucinogenic Spores", "<b>DC 14 Wis save</b> or misjudge distance and direction for <b>10 minutes</b> (Disadvantage on Perception and Survival)."),
  ("Bioluminescent Bloom", "Tiny fungi flare; the chamber is Bright Light for <b>1 hour</b>, revealing tracks, carvings and hidden cracks."),
  ("Rapid Fungal Growth", "Fungal mats spread: the floor becomes Difficult Terrain and older tracks are erased."),
  ("Slippery Mould", "Moving faster than half speed: <b>DC 12 Dex save</b> or fall Prone and slide <b>10 ft</b>."),
  ("Corpse Fungus", "Mushrooms grow from old bones. Disturb them to glimpse the dead creature's final memories."),
  ("Crystal Resonance", "Crystals hum at loud noises. A second loud impact shatters them: <b>2d6 piercing</b> within 10 ft."),
  ("Magnetic Ore", "Medium or heavy metal armour costs <b>10 ft</b> of Speed; loose metal slides toward the walls."),
  ("Compass Failure", "Compasses spin. Checks to find direction have Disadvantage for <b>1d4 hours</b>."),
  ("Crystal Growth", "Over <b>1d10 minutes</b>, crystals seal one opening and crack open another."),
 ]),
 ("Heat, Cold &amp; Strange Physics", [
  ("Steam Burst", "Within 15 ft: <b>DC 14 Con save</b> or <b>2d8 fire</b> and Blinded until the end of their next turn."),
  ("Magma Crack", "Crossing a glowing fissure: <b>DC 13 Athletics or Acrobatics</b>; fail and take <b>2d6 fire</b>, stuck on the wrong side."),
  ("Sudden Heat Vent", "Scalding air for <b>10 minutes</b>; strenuous activity forces Con saves."),
  ("Cold Pocket", "Water freezes, stone turns slick, and resting here needs protection from the cold."),
  ("Ice Formation", "Ice seals one passage, but bridges nearby water or mud."),
  ("Gravity Shift", "For <b>1 minute</b>: jumps double, carrying capacity doubles, falling damage halves."),
  ("Heavy Gravity", "For <b>1d4 minutes</b>: Speed halved, Disadvantage on Str checks, loose objects nearly impossible to lift."),
  ("Sideways Pull", "Gravity tilts toward a wall: <b>DC 14 Dex save</b> or fall up to <b>20 ft</b> sideways and take falling damage."),
  ("Floating Stones", "Pebbles rise. Falling creatures descend at half speed; loose gear drifts toward the ceiling."),
  ("Time-Lost Chamber", "Nothing feels odd, but after <b>10 minutes</b> here, <b>1d4 hours</b> have passed outside."),
 ]),
 ("Navigation &amp; the Impossible", [
  ("Echo of the Future", "Voices ahead turn out to be the party's own conversation, from a few minutes in the future."),
  ("Memory Fog", "Crossing a boundary: <b>DC 13 Wis save</b> or forget which tunnel you came in by until you leave."),
  ("Impossible Passage", "After <b>10 minutes</b> the tunnel returns the party somewhere they've been, with one detail changed."),
  ("Moving Maze", "Grinding stone. Intersections shift and existing maps are partly wrong."),
  ("Hidden Passage Opens", "A tremor splits a wall. Behind it, fresh air, strange light or signs of recent use."),
  ("Route Sealed", "Stone crashes down behind the party. The only ways now are deeper or unexplored."),
  ("Perfect Silence", "No sound beyond <b>5 ft</b>: speech is hard and hearing-based Perception automatically fails."),
  ("Endless Echo", "For <b>1 hour</b>, Disadvantage on finding the distance or direction of any sound."),
  ("Safe Cavern", "A dry, stable chamber with clean air and one entrance. A Short Rest here triggers no further events."),
  ("The Mountain Moves", "A huge shift: passages collapse, fissures open, rivers change course, and every map is now unreliable."),
 ]),
]

POTIONS = [
 "Restore <b>3d12</b> Hit Points.", "Gain Darkvision for <b>8 hours</b>.", "Your hair instantly grows three feet.",
 "You shrink to the size of a beetle for <b>1d6 hours</b>.", "Weightless for 1 minute; you drift upward until something stops you.",
 "For 24 hours, every lie spoken within 30 ft tastes bitter.", "A tiny elemental appears and silently follows you until sunrise.",
 "You fall asleep for exactly 1 minute and dream of a real place.", "Every flower within 60 ft blooms at once.",
 "Resistance to fire damage for 1 hour.", "You're Invisible, but only while nobody is looking directly at you.",
 "Your reflection stops copying you perfectly.", "Your voice becomes impossibly beautiful; every song sounds professional.",
 "Your footprints glow faintly for a day.", "For 1 hour you understand every spoken language but can speak none.",
 "You swap bodies with the nearest willing creature for 10 minutes.", "Every candle within 100 ft goes out at once.",
 "A random nonmagical item in your pack becomes permanently indestructible.", "Your blood sparkles like starlight for a week.",
 "A spectral raven lands nearby and won't leave until fed.", "Your age changes by <b>1d20</b> years for 1 hour.",
 "You immediately forget why you drank the potion.", "Every coin you touch turns warm.", "You hear nearby plants whispering.",
 "The next spell you cast costs no spell slot.",
 "Every animal reacts as if it already knows you.", "You can smell magic for 8 hours.",
 "Your skin slowly turns to polished crystal; it fades after an hour.", "You grow translucent butterfly wings. Beautiful, flightless.",
 "Your shadow refuses to follow you for the rest of the day.", "A childhood memory becomes visible around you for 1 minute.",
 "Rain falls only within 10 ft of you.", "Your eyes permanently turn brilliant gold.", "Every closed door within 60 ft unlocks.",
 "Gravity reverses for every loose object within 20 ft.", "The next creature you touch trusts you immediately.",
 "Tiny glowing butterflies trail behind you as you walk.", "Your heartbeat is audible to everyone nearby.",
 "You can only speak in questions until sunset.", "You hear ghosts with unfinished business until one finds peace.",
 "Your body turns to living water for 1 minute.", "You see invisible doors between worlds.",
 "A future you appears for ten seconds and refuses to answer questions.", "Your face becomes that of the last person you shook hands with.",
 "You're sure someone invisible is following you. The DM decides if that's true.",
 "For a week, your dreams are shared with a random creature somewhere in the world.",
 "Ask the DM one question about this place; the answer is true, but one sentence only.",
 "You see souls that never found peace until you help one move on.", "Roll twice on this table. Both happen.",
 "A legendary alchemist made this. The DM invents a unique effect nobody has ever seen.",
]

INGREDIENTS = [
 "A black candle made from wax collected at a funeral.", "A silver coin placed beneath the tongue of someone who died unnamed.",
 "A handful of grave soil taken before sunrise.", "The final page of a diary whose owner disappeared.",
 "A mirror that has reflected a murder.", "Three drops of blood willingly given by an enemy.",
 "A wedding ring from a marriage that ended in betrayal.", "A feather from a raven that nested in a cemetery.",
 "A lock of hair cut from someone while they dreamed.", "Ashes of a letter that was never delivered.",
 "A bell that has only ever rung for the dead.", "A tooth from a creature that died laughing.",
 "Rainwater collected during an eclipse.", "The shadow of a flame trapped in a glass bottle.",
 "A needle used to stitch a burial shroud.", "A flower grown on an unmarked grave.",
 "Rope once used in an execution.", "A page torn from a forbidden holy text.",
 "A tiny bone carved with the true name of someone still alive.", "A key from a house that no longer exists.",
 "The first tear shed at a funeral.", "A burnt portrait in which one face remains untouched.",
 "Salt gathered from a mourner's tears.", "A broken holy symbol from someone who lost their faith.",
 "A candle wick made from the hair of three different people.",
 "A coin stolen from a beggar and never spent.", "Bone from a creature that cannot normally die.",
 "A glass eye that sometimes looks a different way.", "The name of a forgotten god in fresh ink.",
 "A dried moth from inside a sealed tomb.", "A drop of poison that has already killed once.",
 "Red thread tied around a corpse's wrist.", "A child's toy buried with its owner.",
 "Stained glass from an abandoned temple.", "A bottle holding someone's final breath.",
 "A stone from the exact spot someone vanished.", "A black pearl from an animal that shouldn't make pearls.",
 "A page whose writing has mysteriously vanished.", "A candle that burns colder instead of hotter.",
 "Hair from someone whose name has been erased from history.", "Chalk made from powdered bone and moonstone.",
 "An hourglass filled with ashes instead of sand.", "A preserved insect that moves when no one watches.",
 "A mask worn by someone in their final moments.", "Blood from someone who returned from death.",
 "A confession never read by its intended recipient.", "A shrine flame kept burning ever since it was stolen.",
 "A gravestone fragment bearing a participant's name.", "A sealed box that softly knocks from inside.",
 "Something belonging to the ritual's true target, whether the participants know it or not.",
]

CAVE_ATMOS = [
 "Warm sunlight through cracks in the ceiling.", "A gentle stream drips steadily from above.", "Glowing spores drift in the air.",
 "Unnaturally silent; even footsteps sound muted.", "A soft melody echoes from deeper inside.",
 "Wet stone, moss and something unfamiliar.", "A warm breeze from a tunnel with no visible end.",
 "Shadows stretch the wrong way.", "Strangely familiar to one character.", "Echoes as if the cave were far larger.",
]
CAVE_FEATURE = [
 "A huge glowing tree beneath an opening in the ceiling.", "A crystal-clear underground pond.", "Floating stone monoliths.",
 "Flowers that bloom as footsteps approach.", "A ruined shrine reclaimed by roots and moss.", "Giant mushrooms forming natural arches.",
 "Glowing insects drifting like stars.", "Roots grown into natural thrones.", "A silent underground waterfall.",
 "A circle of ancient white stone pillars.",
]
CAVE_TRACES = [
 "A wounded dryad rests beneath glowing roots.", "A solitary druid has made it home.", "Tiny fey watch from behind rocks and mushrooms.",
 "A sleeping beast lies hidden between stones.", "A ghost quietly tends the underground flowers.", "A lost child claims to have lived here for years.",
 "An elderly hermit greets the party as expected guests.", "Pilgrims kneel silently around the central feature.",
 "A young owlbear nests among the roots.", "Animals rest here peacefully, ignoring the party.",
 "Fresh tea and food are laid out, but no host appears.", "A small campfire is still warm; no footprints lead away.",
 "A basilisk prowls by the water, leaving petrified moss.", "Wet footprints lead deeper but never return.",
 "A wounded griffon hides in the shadows, too weak to fly.", "A warning was carved into the wall hours ago.",
 "Kobolds watch from narrow cracks in the walls.", "Old tools and bedding: someone once lived here.",
 "A stone golem stands still until someone touches the feature.", "No sign anyone has entered for centuries.",
]

SAFE_LOCATION = [
 "Beneath a crowded bakery", "Inside a sealed section of the city wall", "Below an old public bathhouse",
 "Behind the cellar of a busy tavern", "Inside an abandoned roadside shrine", "Above a noisy blacksmith's workshop",
 "Beneath a family mausoleum", "In the attic of a wealthy merchant", "Below a laundry by the river",
 "Behind the stage of a small theatre", "In a warehouse full of empty crates", "Beneath a stable near the city gates",
]
SAFE_ENTRANCE = [
 "A heavy hidden trapdoor", "A false wall opened by removing one particular brick", "A cellar shelf that turns when three bottles are pulled",
 "A drain grate unlocked with a narrow iron key", "A floor hatch under a permanently occupied table",
 "A chimney passage reached from the neighbouring roof", "A shrine door that opens to the correct prayer",
 "A cargo lift lowered only on a coded bell signal", "A mirror that becomes a doorway by candlelight",
 "A locked cupboard leading to a narrow crawlspace",
]


def _rows(tid, label, die, items, tiers=None, per=2):
    out = [f'<div class="tblhead kwn" data-tblhead="{tid}"><span class="n">{die}</span><span>{label}</span></div>']
    for i, it in enumerate(items):
        if tiers and i % (len(items) // len(tiers)) == 0:
            out.append(f'<div class="tier kwn">{tiers[i // (len(items) // len(tiers))]}</div>')
        if per == 2:
            lo, hi = 2 * i + 1, 2 * i + 2
            n = f"{lo:02d}–{hi:02d}" if hi < 100 else "99–00"
        else:
            n = str(i + 1)
        body = f'<span class="t">{it[0]}.</span> {it[1]}' if isinstance(it, tuple) else it
        out.append(f'<div class="row{" odd" if i % 2 == 0 else ""}" data-tbl="{tid}"><span class="n">{n}</span><span>{body}</span></div>')
    return out


def underground(h2):
    items = [e for _, group in UNDERGROUND for e in group]
    tiers = [f"{10*k*2+1:02d}–{(k+1)*20 if k < 4 else '00'} · {lab}" for k, (lab, _) in enumerate(UNDERGROUND)]
    return ([h2("d100 Underground Environmental Effects", "sec:under", "Underground effects; Caves, hazards; Hazards", C.CREDIT_EA),
             '<p class="muted kwn"><i>Make caves dangerous without adding another monster.</i></p>']
            + _rows("under", "Environmental effect", "d100", items, tiers))


def hidden_cave(h2):
    return ([h2("Build a Hidden Cave in 5 Minutes", "sec:cave", "Caves, hidden; Cave generator", C.CREDIT_EA),
             '<p class="kwn">Roll once on each table. Set the mood before revealing the wonder: light, echoes, scents and '
             'silence shape a cave long before any creature appears. Players won\'t remember every tunnel, but they\'ll '
             'remember one unforgettable landmark.</p>']
            + _rows("catm", "Atmosphere", "d10", CAVE_ATMOS, per=1)
            + _rows("cfeat", "Feature", "d10", CAVE_FEATURE, per=1)
            + _rows("ctrace", "Traces &amp; Inhabitants", "d20", CAVE_TRACES, per=1))


def safe_house(h2):
    return ([h2("The Safe House Builder", "sec:safe", "Safe houses; Hideouts", C.CREDIT_EA),
             '<p class="kwn">A safe house solves three problems. It must <b>stay unnoticed</b>: it looks normal enough that '
             'people stop paying attention. It needs <b>someone to maintain it</b>, because food spoils, locks break and '
             'neighbours get suspicious. And it needs <b>a way out</b>. A hidden room with no escape route is just a trap '
             'with furniture.</p>',
             '<p class="kwn"><b>1. Where is it hidden?</b> People notice abandoned towers. They don\'t notice the baker '
             'opening early. <i>Ask what the public thinks this place is for: a convincing cover story beats a powerful lock.</i></p>']
            + _rows("sloc", "Location", "d12", SAFE_LOCATION, per=1)
            + ['<p class="kwn" style="margin-top:5pt"><b>2. How do you enter?</b> <i>Give the entrance one visible clue: scratches '
               'on the floor, warm air from a wall, a shelf that\'s suspiciously clean. Players should find secrets by '
               'observation, not only a perfect Investigation roll.</i></p>']
            + _rows("sent", "Entrance", "d10", SAFE_ENTRANCE, per=1)
            + ['<div class="box todo">Tables 3–7 (Caretaker, Original Purpose, Useful Feature, Escape Route, Complication) '
               'to come: send slides 6–12 of the post.</div>'])


def magic(h2):
    return ([h2("d100 Unlabelled Potions", "sec:potions", "Potions, unlabelled; Potions", C.CREDIT_EA),
             '<p class="muted kwn"><i>Every table has that one person. What happens when they drink it?</i></p>']
            + _rows("pot", "Effect", "d100", POTIONS)
            + [h2("d100 Dark Ritual Ingredients", "sec:ritual", "Ritual ingredients; Rituals", C.CREDIT_EA),
               '<p class="muted kwn"><i>Every ritual needs something that should never have been found. The darker the ritual, '
               'the more personal the price.</i></p>']
            + _rows("ing", "Ingredient", "d100", INGREDIENTS))
