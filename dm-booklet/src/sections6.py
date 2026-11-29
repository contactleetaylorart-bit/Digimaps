"""Batch 6: more class rumours, Speak with Animals, terrain, travel villains, smells, wild magic."""
import content as C
from sections4 import _rows

EXTRA_RUMOURS = [
 ("Ranger", "“How do they always know which way is north?”",
  "Nobody understands it, and nobody wants to ask. Some say rangers smell rain three days ahead; others say they talk to birds. One old hunter swears a ranger vanished into the woods and came back two weeks later with a deer, three rabbits and somehow a new dog. They always return with one more animal than they left with."),
 ("Rogue", "“Count your silver.”",
  "Everyone knows rogues steal things, and rogues know everyone knows, which makes it all rather awkward. Folk watch their loose coins, unattended pies and anything shiny. If something goes missing there's only one explanation, even when the rogue hasn't done anything. Which, according to most rogues, is deeply unfair. This time."),
 ("Warlock", "“No… absolutely not!”",
  "Nobody knows where their power comes from, and nobody wants to. Parents warn children not to accept strange gifts; merchants get nervous when warlocks smile. Every village has someone who met a warlock whose shadow moved before they did. Nobody knows if the stories are true, and they'd very much like to keep it that way."),
]

MINDSET = [("Territorial", "intruders, territory, safety"), ("Predatory", "weakness, blood, movement"), ("Social", "hierarchy, trust, emotion"),
           ("Fearful", "escape routes, danger"), ("Curious", "new objects, sounds, magic"), ("Instinctive", "hunger, weather, survival")]
COMMS = [("Emotions &amp; feelings", "“Bad place. Fear there. Hurt-smell.”"), ("Smells &amp; sensations", "“Wet earth. Smoke. Iron-blood.”"),
         ("Simple images", "<i>flashes of trees, teeth, moonlight</i>"), ("Broken words", "“Small men. Loud. Fire sticks.”"),
         ("Repetitive instincts", "“Run. Hide. Run. Hide.”"), ("Surprisingly intelligent", "<i>calm, eerie, almost human</i>")]
NOTICES = [("Wolf", "weakness, fear, blood, movement"), ("Crow", "corpses, shiny things, strange behaviour, storms"),
           ("Horse", "nervousness, aggression, unsteady footing, loud sounds"), ("Cat", "attention, comfort, trust, disrespect"),
           ("Owl", "silence, hidden movement, watching eyes, night activity"), ("Rat", "food, disease, hiding places, tension"),
           ("Deer", "sudden movement, predator scent, noise, safe paths"), ("Spider", "vibrations, trapped movement, patience, disturbance"),
           ("Snake", "heat, fear, heartbeats, nearby motion"), ("Dog", "emotion, loyalty, lies, familiar scents"),
           ("Hawk", "exposed targets, fast movement, weakness, open ground"), ("Bear", "confidence, territory, food, threat displays")]

TERRAIN = [  # terrain, movement, navigation, visibility, hazards, creatures
 ("Plains", "Normal", "Easy", "Very high", "", "wolves, bandits, centaurs"),
 ("Forest", "Often difficult", "Moderate", "Low", "", "beasts, fey, goblins"),
 ("Hills", "Often difficult", "Moderate", "High", "", "ogres, trolls"),
 ("Mountains", "Mostly difficult", "Hard", "Variable", "avalanches, falling rocks, narrow paths", "griffons, dragons"),
 ("Swamp", "Mostly difficult", "Very hard", "Low", "quicksand, deep mud, toxic gases", "crocodiles, lizardfolk"),
 ("Desert", "Often difficult", "Very hard", "Very high", "sandstorms, extreme heat, dehydration", "scorpions, blue dragons"),
 ("Arctic", "Often difficult", "Hard", "High", "blizzards, thin ice, frostbite", "remorhazes, winter wolves"),
 ("Jungle", "Mostly difficult", "Hard", "Very low", "poisonous plants, disease, dense vines", "yuan-ti, giant snakes"),
 ("Coast", "Normal", "Moderate", "High", "cliffs, rogue waves, strong tides", "sahuagin, merfolk"),
 ("Underdark", "Often difficult", "Hard", "Very low", "see the Underground Effects table", "drow, mind flayers"),
]

LOOKS_VILLAIN = [
 "A towering figure in spiked black armour, cloak dragging through ash, eyes burning crimson.",
 "A skeletal rider in funeral robes on a silent, eyeless horse.", "A pale noble with bloodstained gloves and a crown of thorns.",
 "A horned silhouette wreathed in drifting shadow and cold mist.", "A masked executioner with an enormous axe over one shoulder.",
 "A gaunt mage wrapped in chains etched with glowing runes.", "A towering knight in cracked obsidian plate, face hidden in darkness.",
 "A hooded figure dragging a coffin on a chain, humming softly.",
 "A cloaked figure whose shadow moves independently, and wrongly.", "A scarred warlord with glowing sigils carved into their skin.",
 "A floating robed entity whose feet never touch the ground.", "A figure circled by ravens and whispering voices.",
]
NOT_VILLAIN = [
 "Carefully bottle-feeding three abandoned baby rabbits.", "Knitting an extremely tiny sweater with intense concentration.",
 "Teaching children to draw smiling suns in the dirt.", "Trying to rescue a kitten stuck inside their own helmet.",
 "Patiently braiding flowers into a travelling merchant's hair.", "Apologising profusely to a tree after bumping into it.",
 "Blowing soap bubbles and laughing each time one pops.", "Sitting on a stump reading a very wholesome romance novel.",
 "Cooking a huge pot of soup and offering free bowls to travellers.", "Singing gentle lullabies to a nervous pack mule.",
 "Painting cheerful faces on roadside stones.", "Helping a duck cross the road, with absolute seriousness.",
]

SMELLS = [
 "Wet moss and cold stone", "Iron blood and damp leather", "Old ash and charred wood", "Stagnant water and algae",
 "Sulphur and warm mineral fumes", "Mildew and rotting cloth", "Animal fur and straw bedding", "Rust and oily metal",
 "Peat smoke hanging in still air", "Sweet rot, like overripe fruit", "Freshly turned wet earth", "Burnt herbs and resin",
 "Cold wax and dust", "Spoiled grain and mould", "Bitter tannins and bark", "Acid fumes stinging the nose",
 "Dried blood and stone dust", "Stale breath in enclosed air", "Fungal spores and decay", "Tallow and smoke",
 "Old parchment and glue", "Damp wool and sweat", "Sulphurous sparks, as after lightning", "Brackish water and shells",
 "Ozone and scorched air", "Fermented mash and sour ale", "Tar and pitch", "Crushed insects and dust",
 "Medicinal herbs and bitterness", "Cold ashes and soot", "Lichen and mineral chalk", "Stale incense and stone",
 "Rotting leaves and compost", "Copper coins and damp pockets", "Burnt sugar and caramelising sap", "Salt and drying seaweed",
 "Toxic sweetness, like wilted flowers", "Hot metal and forge scale", "Rancid fat and bone marrow", "Mushroom caps and loam",
 "Sour milk and clay", "Spilled wine and old wood", "Dust and forgotten stone", "Chalk powder and dryness",
 "Cold iron and damp chains", "Burnt feathers and ozone", "Wet fur and animal musk", "Cave air and mineral damp",
 "Ancient rot and sealed chambers", "Something sweet beneath decay",
]

WILD = [
 "Roll on this table at the start of each of your turns for 1 minute, ignoring this result.",
 "Lose all sorcery points: take 1d6 force per point lost, and gain that much temp HP for 1 hour.",
 "Roll twice, ignoring this result on later rolls.", "You cast <i>See Invisibility</i> on yourself.",
 "A halo of letters appears: for 1 hour you know when anyone you can hear is lying.",
 "For 1 minute, flammable objects you touch (not held by another) burst into flame. Giggling comes from the fire.",
 "You cast <i>Dragon's Breath</i>; random damage type.", "You cast <i>Fireball</i> (level 3) centred on yourself.",
 "You cast <i>Ice Storm</i> (level 4) centred on yourself.", "You cast <i>Magic Missile</i> at level 5.",
 "You cast <i>Enlarge/Reduce</i> on yourself (reduce).", "Roll a d10: your height changes by that many inches (odd shrink, even grow).",
 "Ill omen: once, the DM may force Disadvantage on one of your D20 Tests.", "You cast <i>Confusion</i> centred on yourself.",
 "You cast <i>Hold Person</i> on a creature within 20 ft, or on yourself if you choose none.",
 "For 1 minute, regain 5 HP at the start of each of your turns.",
 "For 10 minutes you speak in a stranger's voice. Disruptive to everyone else; normal to you.",
 "You grow a long feather beard, which explodes from your face when you next sneeze.",
 "For 1 minute, creatures within 30 ft gain 5 temp HP at the start of your turn (doesn't stack).",
 "You cast <i>Grease</i> centred on yourself.", "Your hair turns bright pink.",
 "Creatures have Disadvantage on saves against the next spell you cast within 1 minute.",
 "Creatures of your choice within 30 ft have Advantage on saves against the next effect that forces one.",
 "Your skin turns vibrant blue until <i>Remove Curse</i> ends it.",
 "Earth fills every 5-ft space around you (creatures pushed out); each section has AC 17 and 20 HP.",
 "An eye opens on your forehead: Advantage on sight-based Perception for 1 hour.",
 "Iron fists for 1 minute: you can't use your fingers, but Unarmed Strikes deal 1d6 bludgeoning.",
 "For 1 minute, spells that take an action take a Bonus Action instead.",
 "Mildly drunk for 1 hour: Disadvantage on Concentration saves.", "Teleport up to 60 ft to a space you can see.",
 "For 1 minute, after casting an action spell, winds carry you 15 ft without provoking Opportunity Attacks.",
 "You're on the Astral Plane until the end of your next turn, then return.",
 "You cast <i>Misty Step</i>, arriving in a burst of delicious food.",
 "Maximise the damage of the next damaging spell you cast within 1 minute.",
 "For 1 minute, you can cast <i>Ray of Frost</i> as a Bonus Action.",
 "Roll a d10: your age changes by that many years (odd younger, even older; minimum 1).",
 "Your next damaging spell within 1 minute also knocks its targets Prone.",
 "1d6 flumphs appear within 60 ft, terrified of you. They vanish after 1 minute.",
 "For 1 hour you leave a trail of flowers, fungi and moss.", "Regain 2d10 HP.",
 "Swap places with a creature of your choice within 60 ft, in a puff of smoke.",
 "You become a potted plant until your next turn: Incapacitated and vulnerable to all damage. If the pot breaks, you revert.",
 "You cast <i>Grasping Vine</i>.", "For 1 minute, teleport up to 20 ft as a Bonus Action each turn.",
 "For 1 minute, you're moved 5 ft in a random direction at the end of each turn.", "You cast <i>Levitate</i> on yourself.",
 "For 1 hour you can walk on walls and ceilings.", "A unicorn (DM-controlled) appears within 5 ft for 1 minute.",
 "A booming voice narrates your thoughts and actions for 1 minute, audible 100 ft away.",
 "For 1 minute you can't speak; pink bubbles float from your mouth instead.",
 "You cry uncontrollably for 1 minute; trying to talk brings wild hiccups and snot.",
 "A spectral shield for 1 minute: +2 AC and immunity to <i>Magic Missile</i>.",
 "A banana appears on your shoulder for 1 minute. Held in hand or mouth, it grants +2 to all saves.",
 "Immune to alcohol for 5d6 days; a tattoo reading “sober” appears on your forehead for as long.",
 "Up to four creatures of your choice within 60 ft are knocked Prone.", "Your hair falls out; it regrows within 24 hours.",
 "Your skin rots: Disadvantage on Persuasion, but undead ignore you unless attacked. <i>Greater Restoration</i> cures it.",
 "A modron (DM-controlled) appears within 5 ft for 1 minute.",
 "Speak with small animals for 1 hour. They're eager to tell you every secret they know.",
 "Regain your lowest-level expended spell slot.", "Your eyes glow like multicoloured lanterns for 24 hours.",
 "For 1 minute you can only shout.", "You cast <i>Entangle</i> centred on yourself.", "You cast <i>Fog Cloud</i> centred on yourself.",
 "Psychic feedback: you and a creature within 60 ft take 6d6 psychic and are Stunned until the end of your next turn.",
 "Up to three creatures of your choice within 30 ft take 4d10 lightning.",
 "An illusory you runs at the nearest enemy within 60 ft next turn and explodes: 3d10 force in 20 ft. No enemy? It runs at you.",
 "You hear the nearest creature say something hurtful, and are Frightened of it until the end of your next turn.",
 "A random creature within 30 ft is Charmed by you until the end of your next turn.",
 "Every creature within 30 ft is Invisible for 1 minute (ends for a creature that attacks or casts).",
 "You need no food, only a cup of tea a day. Rolling this again reverts it.", "Resistance to all damage for 1 minute.",
 "You cast <i>Fear</i>.",
 "A random creature within 60 ft is Poisoned for 1d4 hours. It can use an action to vomit, taking 3d10 poison to end it.",
 "You cast <i>Stoneskin</i> on yourself; your Speed is 10 ft while it lasts.",
 "You shed bright light 30 ft for 1 minute; anyone ending a turn within 5 ft is Blinded until the end of its next turn.",
 "You cast <i>Speak with Dead</i> on the next corpse you touch.",
 "You cast <i>Polymorph</i> on yourself. Fail the save and you're a sheep.",
 "You cast <i>Bestow Curse</i> (level 5) on the next creature you touch.",
 "Illusory butterflies and petals swirl within 10 ft for 1 minute.", "A tremendous farting noise, audible 300 ft away.",
 "Take one additional action immediately.", "Your tongue turns silver: speak and understand all languages for 1 hour.",
 "Every creature within 30 ft takes 1d10 necrotic; you regain HP equal to the total.",
 "A burst of colour: every creature within 30 ft except you regains 3d10 HP.", "You cast <i>Mirror Image</i>.",
 "You cast <i>Detect Thoughts</i> for 1 hour without Concentration; each action spent focusing deals you 1d6 psychic.",
 "Pustules burst: creatures within 5 ft take 3d10 acid, and you have Disadvantage on Charisma checks for 1d6 days.",
 "You cast <i>Web</i>.", "Invisible and silent for 1 minute; ends if you attack or cast.", "You learn a random level 1 spell.",
 "If you die within the next minute, you return as if by <i>Reincarnate</i>.",
 "Advantage on Strength, Dexterity and Constitution checks for 1 minute.", "You grow one size larger for 1 minute.",
 "For 1 minute, strike a pose as an action: a creature that sees you gains a d8 inspiration die (no stacking).",
 "You and every creature within 30 ft are vulnerable to piercing for 1 minute.",
 "Reroll. Spend 1 sorcery point per step to move up or down the table from the result.",
 "Faint, ethereal music surrounds you for 1 minute.", "A pillar of wild magic erupts; regain all expended sorcery points.",
 "You cast <i>Greater Restoration</i> on yourself and regain all lost HP.",
]


def _tbl(head, rows, cls=""):
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'


def extra_rumours():
    return [f'<div class="rumour" data-index="Rumours, {c.lower()}"><div class="qt"><span class="cls">{c}.</span> {q}</div>{b}</div>'
            for c, q, b in EXTRA_RUMOURS]


def animals(h2):
    return [h2("Running <i>Speak with Animals</i>", "sec:animals", "Speak with Animals; Animals", C.CREDIT_EA),
            '<p class="kwn">The spell grants understanding, not human intelligence. The creature still thinks like an animal, so every '
            'answer should be filtered through instinct, memory and sensation. Roll or pick on each step.</p>',
            '<h3 class="kwn">1. Its Mindset</h3><p class="muted kwn"><i>It answers every question through this lens.</i></p>',
            _tbl(["d6", "Mindset", "Focus"], [(i + 1, f"<b>{m}</b>", f) for i, (m, f) in enumerate(MINDSET)], "d4"),
            '<h3 class="kwn">2. How It Communicates</h3>',
            _tbl(["d6", "Style", "How it sounds"], [(i + 1, f"<b>{m}</b>", f) for i, (m, f) in enumerate(COMMS)], "d4"),
            '<h3 class="kwn">3. What It Actually Notices</h3>',
            _tbl(["Animal", "Notices"], [(f"<b>{a}</b>", n) for a, n in NOTICES])]


def terrain(h2):
    return [h2("Terrain Cheat Sheet", "sec:terrain", "Terrain; Travel; Navigation", C.CREDIT_EA),
            '<p class="kwn">Terrain shapes a journey in three ways: <b>movement</b> (how fast the party travels), <b>navigation</b> '
            '(how easily they stay on course) and <b>visibility</b> (how far off they spot threats).</p>',
            _tbl(["Terrain", "Movement", "Navigation", "Visibility"], [(f"<b>{t[0]}</b>", t[1], t[2], t[3]) for t in TERRAIN], "crisis"),
            '<div class="box kwn"><h3>Difficult Terrain</h3>Mud, dense growth, steep slopes and rubble: every foot costs an extra foot, '
            'so 30 ft of Speed covers 15 ft. Roads, paths and open ground usually remove the penalty.</div>',
            '<h3 class="kwn">Hazards &amp; Creatures</h3>',
            _tbl(["Terrain", "Hazards", "Typical creatures"], [(f"<b>{t[0]}</b>", t[4] or "<i>few</i>", t[5]) for t in TERRAIN], "crisis")]


def travel_villains(h2):
    return ([h2("Looks Like the Villain… but Isn't", "sec:notbbeg", "Travel encounters; Encounters, travel; Red herrings", C.CREDIT_EA),
             '<p class="muted kwn"><i>Roll on the first table for the figure on the road, then on the second for what they\'re actually '
             'doing. The party will be certain it\'s the main antagonist.</i></p>']
            + _rows("lv", "Final boss energy", "d12", LOOKS_VILLAIN, per=1)
            + ['<div style="height:5pt"></div>']
            + _rows("nv", "Actually just vibing", "d12", NOT_VILLAIN, per=1))


def smells(h2):
    return ([h2("d100 Dungeon Smells", "sec:smells", "Smells; Dungeon description; Senses", C.CREDIT_EA),
             '<p class="muted kwn"><i>Before they see the danger, they smell it. Every dungeon has a scent, and most of them are bad.</i></p>']
            + _rows("smell", "Smell", "d100", SMELLS))


def wild_magic(h2):
    return ([h2("d100 Wild Magic Surge", "sec:wild", "Wild magic; Interruptions",
                "Condensed from the expanded d100 table by u/assiusgodofbooty (r/UnearthedArcana), built on the official Wild Magic Surge table"),
             '<p class="muted kwn"><i>For Wild Magic sorcerers, and for anyone who interrupts the DM (see the House Rules). '
             'Non-sorcerers ignore anything involving sorcery points or reroll it.</i></p>']
            + _rows("wild", "Effect", "d100", WILD, per=1))
