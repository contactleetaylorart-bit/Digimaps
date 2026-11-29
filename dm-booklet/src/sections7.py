"""Batch 7: city generator part 2, settlement reputation, curio shop, low-HP travellers."""
import content as C
from sections4 import _rows
from sections6 import _tbl

PROBLEM = ["Food shortage", "Water contamination", "Rising crime", "Corrupt leadership", "External raids", "Faction conflict",
           "Disease outbreak", "Economic collapse", "Religious tension", "Magical instability", "Missing citizens", "A prophecy of downfall"]
AUTHORITY = ["Noble ruler", "Merchant council", "Military governor", "Religious order", "Arcane circle", "Crime syndicate", "Clan leaders", "Power vacuum"]
STABILITY = ["Stable and respected", "Stable but feared", "Authority questioned", "Secretly manipulated", "Near collapse", "Already fractured"]
ECONOMY = ["Agriculture", "Mining", "Fishing", "Trade crossroads", "Craft production", "Magical services", "Military contracts", "Timber", "Relic trade", "Smuggling"]
LANDMARK = ["Colossal statue", "Great bridge", "Sacred temple", "Ancient well", "Arcane spire", "Ruined palace", "Massive gate", "Market plaza", "Arena", "Gargantuan tree"]
SECRET = ["Built on forgotten ruins", "The leader was secretly replaced", "A monster sleeps beneath the city", "Cult influence", "A vital resource is almost gone",
          "Controlled by a foreign power", "Magic sustains its survival", "The population is shrinking", "Its prosperity is a lie", "A dragon hides nearby",
          "A portal lies beneath the landmark", "Someone knows disaster is imminent"]

REP_LEVELS = [("+10", "Legendary", "Part of the city's story. Your legacy will outlive your stay."),
              ("+8", "Celebrated", "Admired publicly. Your presence changes the room."),
              ("+6", "Local heroes", "Your name carries weight. The town stands behind you."),
              ("+4", "Trusted", "Respect earned. Locals speak openly and warmly."),
              ("+2", "Recognised", "People know your faces. Cautious goodwill."),
              ("0", "Neutral", "Just travellers. No special treatment."),
              ("−2", "Uneasy", "Tolerated, not trusted. Locals stay cautious."),
              ("−4", "Suspicious", "Something feels off. Short conversations, doors close faster."),
              ("−6", "Disliked", "Trust is broken. Merchants hesitate; guards watch closely."),
              ("−8", "Hated", "Seen as a threat. People avoid or openly oppose you."),
              ("−10", "Outlaws", "Rejected. Warrants, bounties and active pursuit.")]
REP_BANDS = ["+10", "+6 to +9", "+2 to +5", "0", "−2 to −5", "−6 to −9", "−10"]
REP_SOCIAL = ["Automatic success on minor social requests; immediate audience with leaders; citizens take risks for you.",
              "Advantage on most Charisma checks with citizens; minor help once a week; locals defend you in disputes.",
              "Advantage on Persuasion with commoners; once a day, Advantage to gather information; small favours free.",
              "No modifiers.",
              "Disadvantage on Persuasion; information takes longer; payment up front for help.",
              "Disadvantage on most social checks; citizens refuse to cooperate and report you to guards.",
              "Social interaction nearly impossible; no services or shelter; reported to authorities at once."]
REP_TRADE = ["Best prices, restricted and rare goods, priority service.",
             "20% off common goods; first pick of new stock; credit without collateral.",
             "10% off; merchants share trade rumours; flexible terms.",
             "Standard prices.",
             "Prices +10–20%; limited access to quality goods; pay up front.",
             "Many merchants refuse service; prices +25% or more; guards called if conflict arises.",
             "No legal trade; black market only, with a risk of betrayal."]
REP_GUARDS = ["Immediate audience with officials; your word counts as evidence; leaders seek your support.",
              "Warnings instead of punishment; reduced fines; officials hear you out first.",
              "Guards are respectful; minor incidents settled informally; red tape eases.",
              "Standard law enforcement.",
              "More inspections and questioning; strict reading of laws; disputes escalate fast.",
              "Assumed guilty in public conflicts; frequent stops and searches; formal requests denied.",
              "Arrest on sight; bounty issued; no political protection."]

CURIO = [
 "A cracked teacup mended with thick gold seams.", "A bundle of mismatched antique keys tied with red thread.",
 "A tarnished hand mirror that slightly warps reflections.", "A jar of perfectly round pebbles sorted by colour.",
 "A brass compass that always points to the nearest door.", "A tiny locked music box missing its key.",
 "A paper fan painted with fading landscapes.", "Spectacles with one lens tinted green.",
 "A chipped porcelain figurine of an unknown saint.", "A wooden pipe carved like a sleeping fox.",
 "A glass vial holding a small drifting feather.", "A coin stamped with a kingdom that never existed.",
 "A ring whose stone changes colour in moonlight.", "A tiny hourglass filled with blue sand.",
 "A bone die with uneven faces.", "A folded map of unfamiliar coastlines.", "A brooch of intertwined serpents.",
 "A pocket watch that ticks irregularly.", "A sealed envelope addressed simply “To You.”", "A small brass bell with no clapper.",
 "A candle that burns with a cold blue flame.", "A key that grows warm near locked containers.", "A locket that hums softly when opened.",
 "A glove that slowly turns transparent while worn.", "A quill that writes in faintly glowing ink.",
 # 51-00: original continuation
 "A snuffbox that is always one pinch from empty.", "A teaspoon that stirs on its own when left in a cup.",
 "A doll whose eyes are shut whenever you look back at it.", "A thimble that makes the wearer's sewing perfectly straight.",
 "A wax seal bearing the crest of a family that died out.",
 "A soldier's journal; the last entry gives directions to a buried chest.", "A torn half of a wedding portrait; the other half is out there.",
 "A ship's bell salvaged from a vessel reported lost last week.", "A knight's gauntlet still gripping a broken sword hilt.",
 "A deed to a manor house that the shopkeeper swears is haunted.", "A bloodstained letter of pardon, unsigned.",
 "A child's drawing of the party, dated twenty years ago.", "A prayer book with one page razored neatly out.",
 "A chess piece carved from a dragon's tooth.", "A ledger of debts, one of them owed by a party member's family.",
 "A jar of left-handed screws.", "A painting of a bowl of fruit, slightly less ripe each day.",
 "A single very elegant boot. Wrong size for everyone.", "A stuffed owl wearing a tiny monocle.", "A bag of sand from a beach nobody can name.",
 "A cookbook in which every recipe is for soup.", "A wooden spoon with a strong opinion of itself. It does not speak; you can just tell.",
 "A box of buttons, each from a different coat.", "A mirror that only reflects the back of your head.",
 "A tin of mints that are, inexplicably, warm.",
]

LOW_HP = [
 "A warrior wrapped in excessive bandages, insisting they're fine.", "A wizard clutching an empty component pouch in despair.",
 "A rogue limping dramatically while denying any injury.", "A cleric out of healing, avoiding everyone's eyes.",
 "A fighter carrying their broken shield like a memorial.", "A ranger covered in scratches, blaming the bushes.",
 "A bard who can only whisper inspiration, hoarsely.", "A sorcerer whose magic sputters like dying sparks.",
 "A monk icing their fists in snow.", "A paladin praying aggressively for spell slots.", "A traveller eating emergency rations while quietly crying.",
 "A mage trying to nap while walking.", "A mercenary dragging their sword behind them.", "A healer pretending a rock is a comfortable seat.",
 "A knight whose armour is dented into strange shapes.", "A scout wearing arrows stuck in their cloak like decorations.",
 "A traveller asking every passer-by for potions.", "A warrior testing each step as if the ground might attack.",
 "A mage blowing on their hands to rekindle their magic.", "A bard using their instrument as a crutch.", "A rogue flinching at every sudden sound.",
 "A cleric staring at an empty holy symbol in disappointment.", "A fighter sitting down mid-path and refusing to move.",
 "A wizard reading spell notes upside down from exhaustion.", "A traveller walking wrapped entirely in blankets.",
 "A hunter whose bowstring snapped hours ago.", "A mercenary bargaining for bandages.", "A mage who keeps forgetting what they were doing.",
 "A warrior using a broken spear as a cane.", "A traveller covered in soot and minor burns.", "A healer who checks your pulse on sight.",
 "A bard humming weakly instead of speaking.", "A knight holding their side dramatically.", "A rogue asking suspiciously about nearby inns.",
 "A wizard whose familiar is carrying them, emotionally.", "A fighter staring at distant smoke with dread.", "A traveller rationing the last sip of water.",
 "A cleric trying to remember one last prayer.", "A ranger leaning on a tree as if it's a friend.", "A mage who startles themselves awake every few steps.",
 "A warrior refusing help out of stubborn pride.", "A traveller who insists they just need a short rest.", "A bard recounting recent near-death experiences in detail.",
 "A scout whose map is soaked in blood.", "A mage who can't stop shivering after a magical backlash.", "A paladin whose armour is held together with cloth strips.",
 "A rogue guarding a single remaining potion intensely.", "A fighter swinging slowly, just to test their arm.", "A healer who looks worse than their patients.",
 "A traveller on 1 HP eating snow and reconsidering their life choices.",
]


def city_gen(h2):
    def d(tid, label, die, items):
        return _rows(tid, label, die, items, per=1)
    return ([h2("City Generator: Conflict &amp; Power", "sec:citygen", "City generator; Settlements, generating", C.CREDIT_EA),
             '<p class="kwn">Roll once on each table. Every settlement has a pressure point driving its story, someone who truly holds power, '
             'something that keeps it alive, a landmark everyone knows, and a truth outsiders don\'t.</p>']
            + d("cprob", "Core problem", "d12", PROBLEM) + ['<div style="height:5pt"></div>']
            + d("cauth", "Who holds authority", "d8", AUTHORITY) + ['<div style="height:5pt"></div>']
            + d("cstab", "How stable is it?", "d6", STABILITY) + ['<div style="height:5pt"></div>']
            + d("cecon", "Main economy", "d10", ECONOMY) + ['<div style="height:5pt"></div>']
            + d("cland", "Landmark", "d10", LANDMARK) + ['<div style="height:5pt"></div>']
            + d("csec", "Hidden truth", "d12", SECRET))


def reputation(h2):
    out = ['<div class="pagebreak"></div>',
           h2("Settlement Reputation", "sec:rep", "Reputation; Settlements, reputation", C.CREDIT_EA),
           '<p class="kwn">When the party enters a new settlement their Reputation starts at <b>0</b>. It runs from <b>−10 to +10</b> and '
           'reflects how the whole population sees them. It only shifts when actions become <b>public</b>: if no one knows, the settlement '
           'doesn\'t react. Your actions do not disappear. The city remembers.</p>',
           _tbl(["Rep", "Standing", "How it feels"], [(f"<b>{a}</b>", f"<b>{b}</b>", c) for a, b, c in REP_LEVELS], "crisis"),
           '<h3 class="kwn">How It Changes</h3>',
           _tbl(["Shift", "Typical cause"], [("<b>±1</b>", "Publicly helping or offending someone; minor property damage; visible generosity or disrespect"),
                                            ("<b>±2–3</b>", "Solving a public problem; exposing corruption; injuring civilians; aiding criminals"),
                                            ("<b>±4+</b>", "Saving the settlement; large-scale destruction; killing or protecting a key public figure")], "crisis"),
           '<h3 class="kwn">Social Reactions</h3>',
           _tbl(["Rep", "Effect"], [(f"<b>{b}</b>", t) for b, t in zip(REP_BANDS, REP_SOCIAL)], "crisis"),
           '<h3 class="kwn">Trade &amp; Prices</h3>',
           _tbl(["Rep", "Effect"], [(f"<b>{b}</b>", t) for b, t in zip(REP_BANDS, REP_TRADE)], "crisis"),
           '<h3 class="kwn">Guards &amp; Politics</h3>',
           _tbl(["Rep", "Effect"], [(f"<b>{b}</b>", t) for b, t in zip(REP_BANDS, REP_GUARDS)], "crisis"),
           '<h3 class="kwn">Encounters &amp; Opportunities</h3>',
           '<div class="rule"><span class="rh">+7 or higher.</span> Entering a crowded area, roll d6: <b>1–2</b> a merchant offers a gift or discount; '
           '<b>3–4</b> a citizen thanks you publicly; <b>5</b> a noble seeks your help; <b>6</b> free lodging or a public celebration.</div>',
           '<div class="rule"><span class="rh">+2 to +6.</span> Once per visit, the DM may introduce a helpful coincidence: a useful rumour finds you, '
           'an NPC offers help, or a problem quietly resolves in your favour.</div>',
           '<div class="rule"><span class="rh">−2 to −6.</span> When tensions rise, roll d6: <b>1–3</b> suspicious questioning; '
           '<b>4–5</b> a public argument escalates; <b>6</b> a false accusation spreads.</div>',
           '<div class="rule"><span class="rh">−7 to −9.</span> Entering a public district, roll d6: <b>1–2</b> a mob confrontation; '
           '<b>3–4</b> guards intervene aggressively; <b>5</b> a bounty hunter appears; <b>6</b> sabotage or an ambush.</div>',
           '<div class="rule"><span class="rh">−10.</span> No roll: immediate confrontation, an active manhunt, organised opposition.</div>']
    return out


def curio(h2):
    tiers = ["01–20 · Mundane but Odd", "21–40 · Curious Trinkets", "41–60 · Magical or Possibly Cursed",
             "61–80 · Story Hooks &amp; Forgotten Relics", "81–00 · Utterly Useless or Bizarre"]
    return ([h2("d100 Curio &amp; Oddities Shop", "sec:curio", "Shops; Curio shop; Trinkets",
                C.CREDIT_EA + " (01–50); 51–00 original to this almanac"),
             '<p class="muted kwn"><i>Not everything in a curio shop is magical. Some things are broken, some are forgotten, '
             'and some should not be here at all. It\'s probably harmless…</i></p>']
            + _rows("curio", "On the dusty shelf", "d100", CURIO, tiers=tiers))


def low_hp(h2):
    return ([h2("d100 Travellers on Low HP", "sec:lowhp", "Travel encounters; Encounters, travel; Wounded travellers", C.CREDIT_EA),
             '<p class="muted kwn"><i>Bandages, broken shields and denial. Every road has someone running on fumes.</i></p>']
            + _rows("lowhp", "Who you meet", "d100", LOW_HP, tiers=["01–50 · Wounded &amp; Running on Fumes",
                                                                 "51–00 · Exhausted, Desperate &amp; One Hit Away"]))
