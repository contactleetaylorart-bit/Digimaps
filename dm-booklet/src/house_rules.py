"""The DM's own house rules (supplied by the DM, batch 4)."""


def rule(head, text, raw_note=None, index=None):
    idx = f' data-index="{index}"' if index else ''
    rn = f' <span class="raw">({raw_note})</span>' if raw_note else ''
    return f'<div class="rule"{idx}><span class="rh">{head}.</span> {text}{rn}</div>'


def blocks(h2):
    return [
     h2("House Rules &amp; Table Guidelines", "sec:house", "House rules"),
     '<p class="muted"><i>Read at session zero or pass it round the table. Where a rule changes the 2024 rules, '
     'the book version is noted in brackets so everyone knows where we differ.</i></p>',

     '<h3 class="kwn">At the Table</h3>',
     rule("Player agency", "Nobody, the DM included, makes choices that completely take away another player's ability to decide "
          "things about their own character: how they move and speak, being incapacitated for more than 1 minute, or what "
          "happens to their major plot items and arcs.", index="Player agency"),
     rule("Your moment", "Every character may monologue in scenes that matter to them and their backstory. Monologuing constantly, "
          "or cutting into someone else's scene before it has had 5 minutes, won't be tolerated.", index="Monologues; Spotlight"),
     rule("Read it out for the class", "Nobody is expected to know everything, not even the DM. If something is unclear, read it "
          "from the sheet or the book. There's no shame in that. The only thing worth shaming is treating others as if they "
          "should know everything already.", index="Rules lookups; Read it out"),
     rule("Nice things", "At the end of every session we go around the table and say something we liked about each person's "
          "play that session, avoiding repeats as much as we can.", index="Nice things; Session wrap-up"),
     rule("The breather", "Once per session, any player can call a <b>10-minute breather</b>: a real-life intermission for "
          "the bathroom, refreshments or a stretch.", index="Breaks"),
     rule("Don't interrupt the DM", "Talk over the DM and I roll <b>d100 on the Wild Magic Surge table</b>. Some unfortunate, "
          "chaotic fae energy now afflicts you.", index="Wild magic; Interruptions"),
     rule("Jumanji rules", "A die that leaves your tray or hits the floor still counts. If you can retrieve it and it isn't "
          "cocked (another d20 can't balance on top of it), you must use the result.", "2024: no rule", "Dice etiquette; Cocked dice"),

     '<h3 class="kwn">Combat</h3>',
     rule("Critical hits", "On a critical hit, <b>maximise every damage die</b> the attack deals, then <b>roll one extra die</b> "
          "for the base weapon or strike (no enchantments or bonus dice), then add modifiers. <i>For example, a +1 flame "
          "longsword deals 8 + 6 + 1d8 + modifiers.</i>", "2024: roll the damage dice twice", "Critical hits; Natural 20s"),
     rule("Bloodied", "Ask how a foe looks and I'll tell you if it's <b>bloodied</b> (below half its HP). I may describe more "
          "subtle signs as well.", index="Bloodied"),
     rule("Surprise rounds", "If one side approaches unnoticed (the other side failed its Perception), the unnoticing side "
          "is <b>surprised</b>. The sneaking side takes a full round of turns before the surprised creatures join the "
          "initiative order.", "2024: surprised creatures just roll initiative at Disadvantage", "Surprise"),
     rule("Natural 20 on initiative", "You choose where you go in the party's turn order.", index="Initiative; Natural 20s"),
     rule("Last stand", "If your character dies outright, they still get one final <b>action</b> or a final <b>phrase</b> "
          "of up to 25 words.", index="Death; Last stand"),

     '<h3 class="kwn">Healing Potions</h3>',
     rule("Drink or hand over", "Drinking a healing potion, or giving one to an ally within 5 ft, is a <b>Bonus Action</b>.",
          index="Potions"),
     rule("Force-feed", "Getting a potion into an <b>unconscious</b> ally within 5 ft takes your <b>Action</b>.", index="Potions"),
     rule("Throw it", "To heal an ally you can't reach, throw the potion. Make an attack roll like an Unarmed Strike: on a hit "
          "it smashes over them and heals as normal, but they also take <b>1d4 slashing</b> damage from the glass. On a "
          "miss, it's lost.", index="Potions"),

     '<h3 class="kwn">Growth &amp; Help</h3>',
     rule("Levelling up", "When you roll the Hit Die for your new maximum HP, reroll any 1s.", index="Hit points; Levelling up"),
     rule("Inspiration", "Do something heroic, self-sacrificing or simply phenomenal and you earn <b>Inspiration</b>. Spend "
          "it to reroll any D20 Test before the session ends.", index="Heroic Inspiration"),
     rule("I know a guy", "Stuck? Make a convincing case for someone your character knows nearby who could help. If it fits "
          "the world, they exist.", index="I know a guy; Stuck players"),
     rule("Epiphany", "Once per session, ask to roll a <b>d20 for epiphany</b>. The DM then gives you a piece of divine "
          "information.", index="Epiphany; Stuck players"),
     '<div class="box kwn" data-anchor="sec:unity" data-index="Party unity"><h3>For the DM: Party Unity</h3>'
     'There are many ways to get a group of adventurers moving together: an <b>inciting incident</b>, a <b>moral code</b>, '
     'a <b>villain</b>, a <b>backstory</b> or <b>shared memory</b>, <b>forced proximity</b>, a <b>competition</b>, a '
     '<b>collaborative puzzle</b>, a <b>mentor or handler</b>, a <b>contract</b>, and more. Notice when your party is '
     'missing a shared goal, and give them a reason to work together.</div>',
    ]
