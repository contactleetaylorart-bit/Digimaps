"""Batch 5: safe house tables 3-7, Underdark encounters, NPC rumours about adventurers."""
import content as C
from sections4 import _rows

CARETAKER = ["A retired spy who remembers every old signal", "A cheerful baker whose family supports the resistance",
 "A quiet priest protecting political refugees", "A smuggler who runs the safe house like a business",
 "A former city guard with access to patrol schedules", "An elderly healer who asks no questions",
 "A young actor who passes messages through performances", "A nervous merchant trapped by an old debt"]
PURPOSE = ["To hide rebels during an old uprising", "To move contraband beneath the city", "To protect witnesses before important trials",
 "To shelter followers of a forbidden religion", "To extract spies after failed missions", "To hide nobles during a past civil war",
 "To quarantine people carrying a magical curse", "To protect an artefact that was never recovered"]
FEATURE = ["A concealed armoury of basic weapons and disguises", "A speaking tube to the street above",
 "A hidden room warded against divination", "A coded map of patrol routes and checkpoints", "Preserved food and water for ten days",
 "A small alchemy station for changing hair and skin colour", "A rooftop signal visible from allied locations",
 "A stash of forged travel papers", "A secret shrine that can remove one magical tracking mark",
 "A message box linked to a wider underground network"]
ESCAPE = ["A narrow tunnel into the sewers", "A concealed ladder to the neighbouring rooftops",
 "A passage ending beneath a public fountain", "A hidden river gate reached by small boat", "A crawlspace into the building next door",
 "An old burial tunnel beneath the district", "A one-use teleportation circle to an unknown destination",
 "A false prison wagon waiting in a nearby courtyard"]
COMPLICATION = ["The entrance has recently been disturbed", "Someone is already hiding inside", "The caretaker vanished yesterday",
 "Food and medicine are almost gone", "A neighbour has started asking questions", "The escape tunnel has partly collapsed",
 "The city guard is secretly watching the building", "A previous occupant left a dangerous item behind",
 "It was sold without the network knowing", "An enemy knows the location, but not the entrance"]

UNDERDARK = [
 "A lone mushroom farmer carrying glowing fungi in woven baskets.", "A dwarf prospector, beard coated in silver cave dust.",
 "A courier leading six giant cave lizards laden with sealed crates.", "A nervous explorer checking a map that keeps changing.",
 "A travelling cook hunting mushrooms nobody else dares touch.", "A blind old guide navigating confidently by sound alone.",
 "A young scholar sketching every crystal formation.", "A caravan guard travelling alone because everyone else “turned back.”",
 "A tired hunter dragging an enormous cave spider.", "A miner carrying a crystal that glows brighter as you approach.",
 "A merchant selling bottled cave echoes, each a different sound.", "An elderly woman knitting scarves from giant spider silk.",
 "A mushroom collector who trades stories instead of coins.", "A masked jeweller polishing gemstones that seem to blink.",
 "A potion seller whose bottles float gently around their head.", "A bookseller offering journals of explorers who never returned.",
 "A cheerful vendor selling “fresh” cave fish, with no water in sight.", "A tailor weaving cloaks from glowing moss.",
 "A collector carrying dozens of tiny, lovingly named cave snails.", "A mapmaker whose maps only reveal their details underground.",
 "A myconid philosopher eager to debate the meaning of dreams.", "A tiny crystal elemental collecting pebbles with great enthusiasm.",
 "An oddly friendly hook horror, more curious than aggressive.", "A colony of intelligent bats arguing loudly among themselves.",
 "A giant cave slug wearing decorative ribbons.",
 "A luminous insect swarm forming simple symbols in the air.", "A pale cave serpent sleeping peacefully beside the path.",
 "A floating jellyfish-like creature feeding on magical light.", "A tiny earth spirit arranging coloured crystals in perfect circles.",
 "A cave spider silently offering a wrapped bundle, then vanishing.", "A hooded traveller who insists they met the party tomorrow.",
 "A scout on the ceiling who vanishes whenever looked at directly.", "A cloaked figure dragging a heavy chain with no visible end.",
 "A lone survivor asking again and again if you hear “them” scratching.", "A miner desperately trying to bury a glowing object.",
 "A silent knight whose armour bears fresh claw marks.", "A wounded messenger begging you not to follow the tunnel ahead.",
 "A smiling traveller with an empty birdcage that sometimes chirps.", "A priest quietly blessing every stone they pass.",
 "A frightened merchant insisting shadows shouldn't have eyes.", "A furnished living room in the middle of a cavern. Someone invites you in for tea.",
 "A child made of crystal asks whether the sun is real.", "A doorway floats in solid rock. Someone knocks from the other side.",
 "A traveller of living darkness casts no shadow; they <i>are</i> the shadow.", "An upside-down camp hangs from the ceiling, its occupants asleep.",
 "A glowing river flows uphill for several minutes.", "A cloaked figure trades memories instead of coins.",
 "A giant mushroom politely apologises after sneezing glowing spores.", "A procession of silent stone statues walks past carrying candles.",
 "A familiar face greets you warmly; nobody can remember where from.",
]

RUMOURS = [
 ("Artificer", "“What do they even build all day?”",
  "Every invention makes one very concerning noise before something explodes, and some say artificers carry whole workshops in their backpacks. Every story involves flying gears, a strange blue glow and “That wasn't supposed to happen.” <b>Village wisdom:</b> if the artificer starts smiling, take a few steps back."),
 ("Barbarian", "“They don't even feel pain…”",
  "Some folk believe barbarians are simply too angry to die. Every village knows someone who saw one survive an avalanche, a dragon's bite or a fall off a cliff. Nobody wants to be the one who tests it."),
 ("Bard", "“Do they ever sleep?”",
  "Bards apparently survive on wine and bad decisions, spending all night singing and flirting. Every story includes a broken heart, a tavern fight and someone saying, “It seemed romantic at the time.”"),
 ("Cleric", "“Can they ask the gods… anything?”",
  "Most people have never spoken to a god, so they assume clerics have. Villagers slip little requests into the cleric's bag: “Please send rain.” “Help my cows.” “Tell grandma I miss her.” If anyone can deliver a message to the gods, it's probably the cleric."),
 ("Druid", "“I don't trust people who talk to vegetables.”",
  "Nobody's sure what druids eat, but it surely involves leaves. Children whisper that they sleep underground all winter and turn into bears when angry. Some farmers leave extra apples out, just in case."),
 ("Fighter", "“Don't challenge them to anything!”",
  "People underestimate fighters, right up until one wins a sword fight, an archery contest, a drinking game and an arm-wrestle, all before lunch. If someone fights monsters for a living, best not to compete with them."),
 ("Monk", "“Why are they always so calm?”",
  "They don't drink, rarely argue, and beat armoured warriors without a weapon. Rumour says monks catch arrows, walk on water, meditate for weeks without food and knock people out with one finger. Monks never seem interested in correcting the stories."),
 ("Paladin", "“Can they even lie?”",
  "Many believe paladins physically can't break a promise. Children think they glow when telling the truth; others swear a broken oath dulls their armour forever. A paladin's word is trusted more than a king's signature. After all, paladins never break an oath. Right?"),
 ("Sorcerer", "“They were just… born like that?”",
  "Not studying magic makes sorcerers far more suspicious. Magic leaks out when they lose their temper; one supposedly sneezed and set a barn alight. People keep their distance when a sorcerer looks surprised. If a sorcerer apologises, keep running."),
 ("Wizard", "“Careful, I heard they explode if they study too much.”",
  "Everyone knows someone whose cousin's uncle saw a wizard set his own beard on fire. Every story has a fireball, a missing eyebrow and “I can explain.” Some claim wizards must memorise every spell each morning. Nobody's brave enough to ask."),
]


def safe_house_rest():
    return ([
        '<p class="kwn" style="margin-top:5pt"><b>3. Who keeps it running?</b> The caretaker might believe in the cause, owe a debt, '
        'or simply be paid enough to ignore what happens beneath the floorboards. <i>Give them a limit: they won\'t hide killers, '
        'they panic under pressure, they protect the house but not the people in it. That makes them a person, not a service NPC.</i></p>']
        + _rows("scare", "Caretaker", "d8", CARETAKER, per=1)
        + ['<p class="kwn" style="margin-top:5pt"><b>4. Why was it built?</b> The best safe houses existed before the players needed them. '
           '<i>Let history leave marks: old symbols under fresh paint, a ledger of names nobody recognises, a locked room still '
           'belonging to the original owners.</i></p>']
        + _rows("spur", "Original purpose", "d8", PURPOSE, per=1)
        + ['<p class="kwn" style="margin-top:5pt"><b>5. What makes it useful?</b> Clean clothes, a believable disguise and six hours '
           'unwatched can beat another enchanted sword. <i>Pick one strong feature; ten makes it a hidden adventurers\' shop.</i></p>']
        + _rows("sfeat", "Hidden feature", "d10", FEATURE, per=1)
        + ['<p class="kwn" style="margin-top:5pt"><b>6. How do they escape?</b> The way out should lead somewhere useful, not '
           'necessarily safe. <i>Add a cost: the tunnel is flooded, the circle destroys itself, the wagon exposes an allied guard.</i></p>']
        + _rows("sesc", "Escape route", "d8", ESCAPE, per=1)
        + ['<p class="kwn" style="margin-top:5pt"><b>7. What is already wrong? (optional)</b> A perfectly safe safe house creates no '
           'scene. The problem needn\'t start a fight, but it should force a decision.</p>']
        + _rows("scomp", "Complication", "d10", COMPLICATION, per=1))


def underdark(h2):
    return ([h2("d100 Underdark Encounters", "sec:underdark", "Underdark; Encounters, Underdark", C.CREDIT_EA),
             '<p class="muted kwn"><i>People you\'ll meet beneath the surface. Some travellers fear the darkness; others call it home.</i></p>']
            + _rows("udk", "Encounter", "d100", UNDERDARK, tiers=["01–50 · Travellers, Traders &amp; Strange Faces",
                                                               "51–00 · Impossible Meetings Below the World"]))


def rumours(h2):
    out = [h2("What Folk Say About Adventurers", "sec:rumours", "Rumours; Adventurers, rumours; Class rumours", C.CREDIT_EA),
           '<p class="muted kwn"><i>Most common folk never meet adventurers; they meet the stories about them. Use these when a '
           'villager reacts to a party member\'s class. Every hero is a rumour somewhere.</i></p>']
    for cls, quote, body in RUMOURS:
        out.append(f'<div class="rumour" data-index="Rumours, {cls.lower()}"><div class="qt"><span class="cls">{cls}.</span> {quote}</div>{body}</div>')
    import sections6
    out += sections6.extra_rumours()
    out.sort(key=lambda b: b[b.find('cls">')+5:] if 'cls">' in b else '')
    return out
