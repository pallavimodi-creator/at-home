"""OPENHOUSE AT HOME — prototype website (v2), mirroring openhouse.school/open/oh-parent-toddler-club.
Sections: nav · hero (building-blocks) · what-it-is + features · the OH method · premium playmates +
become-an-educator · course catalogue (Goals cards: curiosity/empathy/learns + bundles) · pricing
pop-up (₹750/session · book a session · next-month EOI) · FAQ · footer.
Self-contained (fonts + resized photos base64). Run: python3 build_site.py
"""
import base64, os, io
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
FA = "/Users/pallavimodi/Desktop/lexagod/output/music/brochure_assets"
PH = f"{HERE}/photos"
LOGO_CORAL = "/Users/pallavimodi/Desktop/lexagod/output/brochure_3-5_v2/oh_logo_coral_t.png"
def fb(f): return base64.b64encode(open(f"{FA}/{f}", "rb").read()).decode()
def ib(path, w=760):
    im = Image.open(path).convert("RGB")
    if im.width > w: im = im.resize((w, int(im.height * w / im.width)))
    b = io.BytesIO(); im.save(b, "JPEG", quality=82)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
def logo(p): return "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode() if os.path.exists(p) else ""

CORAL, CREAM, INK, MUTE = "#F25E35", "#F9F2E8", "#2C2B28", "#6b6457"
CAT = {"art": ("#E4A11B", "#FBF1D8"), "language": ("#7FA968", "#EAF2E3"),
       "stem": ("#8E8AC9", "#ECEBF7"), "speaking": ("#5AA6CE", "#E4F1F8")}

# course: title, subject, ages, days, blurb, inside, curiosity, empathy, learns, photo
C = [
    ('drawing faces', 'see any face as simple shapes — and draw real feelings.', "you'll draw: happy, sad & surprised faces from circles & ovals · a face-shape puzzle · your own character portrait.", 'art', 'drawing & colour', ['5-8'], 4, 'palette', 'rimg-draw-faces'),
    ('drawing animals', 'build any creature from circles, ovals & triangles.', "you'll draw: cats, dogs, fish & elephants from simple shapes · a whole animal parade of your own.", 'art', 'drawing & colour', ['5-8'], 4, 'palette', 'rimg-draw-animals'),
    ('portrait drawing', 'proportion, light & shade — a face that really looks like someone.', "you'll learn: the proportion grid · shading from light to dark · a real portrait from a mirror or photo.", 'art', 'drawing & colour', ['8-12'], 6, 'palette', 'rimg-portrait'),
    ('colour theory', 'mix, blend & master the colour wheel.', "you'll explore: primary → secondary mixing · a colour wheel you paint · warm vs cool · a colour-mixed picture of your own.", 'art', 'drawing & colour', ['5-8', '8-12'], 4, 'palette', 'rimg-colour'),
    ('paper models', 'cut, fold & make flat paper stand up in 3D.', "you'll make: cut-&-fold animals · a pop-out card · a paper model that stands on its own.", 'art', 'paper engineering', ['5-8'], 4, 'scissors', 'rimg-paper-models'),
    ('pop-up engineering', 'paper mechanisms that move when you pull a tab.', "you'll build: a v-fold pop-up · a moving pull-tab card · your own pop-up storybook.", 'art', 'paper engineering', ['8-12'], 6, 'scissors', 'rimg-paper-popup'),
    ('warli', "india's oldest art — paint a village that tells a story.", "you'll paint: warli triangle-people, a tarpa dance & a village scene — white on brown, like the warli tribe of maharashtra.", 'art', "india's folk arts", ['5-8'], 4, 'brush', 'rimg-warli'),
    ('mandana', 'folk geometry — patterns from a festive floor.', "you'll create: geometric grids, a festive doorstep pattern & a symmetric peacock — white on red (rajasthan).", 'art', "india's folk arts", ['5-8'], 4, 'brush', 'rimg-mandana'),
    ('madhubani', 'fill every space with fish, peacocks & pattern.', "you'll paint: a big fish & peacock, double-outlined and filled edge-to-edge with pattern (bihar).", 'art', "india's folk arts", ['8-12'], 6, 'brush', 'rimg-madhubani'),
    ('wisdom tales', 'read the panchatantra & jataka — then act out & live each lesson.', "6 tales incl. the panchatantra · jataka tales · tenali raman · akbar & birbal · the empty pot · aesop's fables — each with a talk-about-it activity.", 'language', 'reading', ['5-8', '8-12'], 6, 'book', 'rimg-panchtantra'),
    ('emotions & expressions', 'read feeling-filled stories — then paint, act & name every emotion.', '6 books incl. the colour monster · in my heart · when sophie gets angry · the rabbit listened · glad monster sad monster · today i feel silly.', 'language', 'reading', ['5-8'], 6, 'book', 'rimg-emotions'),
    ('the classics', 'read the timeless classics — and bring each to life with a project.', "6 books incl. peter rabbit · ferdinand · the jungle book · charlotte's web · matilda · swami & friends.", 'language', 'reading', ['5-8', '8-12'], 6, 'book', 'rimg-classics'),
    ('girl power', 'read & perform the stories of brave, brilliant girls & women.', "true tales incl. malala · savitribai phule · kalpana chawla · marie curie · rani lakshmibai — plus 'good night stories for rebel girls' — read, then step into their shoes.", 'language', 'reading', ['5-8', '8-12'], 6, 'book', 'rimg-girlpower'),
    ('make your own storybook', 'invent, write, illustrate & bind a real book to keep.', "you'll write: your characters & plot · a draft you edit · illustrations · a real bound book to keep.", 'language', 'writing & communication', ['5-8', '8-12'], 6, 'pen', 'rimg-storybook'),
    ('make your own magazine', 'report, interview & publish a magazine & newsletter.', "you'll produce: a news report · an interview · a page layout — a mini-magazine and a class newsletter.", 'language', 'writing & communication', ['5-8', '8-12'], 6, 'pen', 'rimg-magazine'),
    ('the word collector', 'gather brilliant words — and use them to say just what you mean.', "you'll collect: dozens of tier-2 words through word-games, picture cards & silly sentences you invent.", 'language', 'writing & communication', ['5-8', '8-12'], 4, 'pen', 'rimg-spellings'),
    ('calligraphy', 'the art of beautiful letters.', "you'll learn: brush-pen strokes · a full alphabet · a hand-lettered quote to frame.", 'language', 'writing & communication', ['8-12'], 6, 'pen', 'rimg-calligraphy'),
    ('words that pop', 'design a poster with playful type & layout.', "you'll design: letter styles · a layout with hierarchy · a finished poster.", 'language', 'writing & communication', ['5-8', '8-12'], 6, 'pen', 'rimg-poster'),
    ('renewable energy', 'make power from the wind — build a wind turbine.', 'build: a wind turbine lighting an led & a pinwheel. experiments: bigger/more blades → brighter? · faster wind → more power?', 'stem', 'science & maths', ['5-8', '8-12'], 4, 'bolt', 'rimg-energy'),
    ('aerodynamics', 'the science of flight — build & fly your own plane.', 'build & fly: a paper glider & a straw-plane. experiments: wing shape vs glide · nose-weight vs flight. + a flight-zone landing game.', 'stem', 'science & maths', ['5-8', '8-12'], 4, 'atom', 'rimg-aero'),
    ('ships & sailing', 'build & sail a boat that carries cargo — the science of floating.', 'build: a foil cargo boat & a sailboat. experiments: how much cargo before it sinks? · hull shape vs stability. + a cargo-loading game.', 'stem', 'science & maths', ['5-8', '8-12'], 4, 'atom', 'rimg-ships'),
    ('magnetism', 'the invisible force — build a magnet machine.', "build: a magnetic maze & a fishing rig. experiments: what's magnetic? · does the pull work through paper & water? + a magnetic fishing race.", 'stem', 'science & maths', ['5-8', '8-12'], 4, 'atom', 'rimg-magnetism'),
    ('the pretend kitchen', 'measure, double & halve — the maths & fractions of cooking.', 'in a pretend kitchen: measure with cups & spoons · double & halve a recipe · share into equal parts · read fractions & proportion.', 'stem', 'science & maths', ['5-8', '8-12'], 4, 'ruler', 'rimg-kitchen'),
    ('make your own game', 'invent the rules, build the board & play.', 'design: the rules · build the board & pieces · playtest & improve your very own game.', 'stem', 'science & maths', ['8-12'], 6, 'ruler', 'rimg-game'),
    ('the block architect', 'build, balance & discover shapes & symmetry.', 'with wooden blocks: build towers, bridges & arches · discover shapes, symmetry & balance · rebuild after it topples.', 'stem', 'science & maths', ['5-8', '8-12'], 6, 'ruler', 'stem-building-blocks'),
    ('map makers', 'read maps & globes — then draw your own world.', "you'll do: a bird's-eye view · invent map symbols & a key · use a compass & scale · map your room, home & street.", 'stem', 'geography & the world', ['5-8', '8-12'], 4, 'globe', 'rimg-maps'),
    ('india', 'a journey across incredible india — monuments, festivals & wildlife.', 'explore: the taj mahal & red fort · diwali, holi & pongal · tigers, elephants & peacocks · a state-by-state food & map journey.', 'stem', 'geography & the world', ['5-8', '8-12'], 6, 'globe', 'rimg-india'),
    ('japan', 'the land of the rising sun — blossoms, bullet trains & ninjas.', 'explore: mount fuji & tokyo · cherry blossom & origami · sushi & ramen · samurai, ninjas & anime · fold a paper crane.', 'stem', 'geography & the world', ['5-8', '8-12'], 6, 'globe', 'rimg-japan'),
    ('thailand', 'the land of smiles — temples, elephants & floating markets.', 'explore: bangkok’s golden temples · elephants & jungles · floating markets · the songkran water festival · thai food.', 'stem', 'geography & the world', ['5-8', '8-12'], 6, 'globe', 'rimg-thailand'),
    ('recycling detective', 'sort, reduce & recycle — and discover why it matters.', "you'll do: the four bins (india's wet/dry/recyclable/hazardous) · a home sorting station · a one-day trash audit + a sorting game.", 'stem', 'science & maths', ['5-8', '8-12'], 4, 'leaf', 'rimg-recycling'),
    ('introduction to chess', 'one piece at a time — from the pawn game to your first full match.', "day 1: set up the board & win the pawn game · day 2: how each piece moves (knight's-tour & capture-all games) · day 3: check, checkmate & stalemate + castling · day 4: opening rules & your first full game.", 'stem', 'logic & enterprise', ['5-8', '8-12'], 4, 'chess', 'rimg-chess'),
    ('elocution', 'recite poems & passages with confidence.', "you'll perform: clear articulation · pace & pause · a poem & a passage recited with confidence.", 'language', 'speaking & drama', ['5-8', '8-12'], 4, 'mic', 'rimg-elocution'),
    ('easy debates', 'share your view & think on your feet.', "you'll practise: forming a view · giving two reasons · a friendly 'convince me' with your educator.", 'language', 'speaking & drama', ['8-12'], 4, 'mic', 'rimg-debate'),
]
BUNDLES = [
    ('the young artist', 'art', 'drawing faces · drawing animals · colour theory', 'draw anything, then bring it to life in colour.', '3 courses', 'palette'),
    ('folk artist of india', 'art', 'warli · madhubani · mandana', "master india's traditional arts, region by region.", '3 courses', 'brush'),
    ('the little book lover', 'language', 'wisdom tales · emotions · the classics · girl power', 'read, feel and fall in love with great books.', '4 courses', 'book'),
    ('the young author', 'language', 'storybook · magazine · calligraphy · words that pop', 'find your voice — stories, poems, news & jingles.', '4 courses', 'pen'),
    ('the young physicist', 'stem', 'aerodynamics · ships & sailing · magnetism', 'discover the invisible rules of the universe.', '3 courses', 'atom'),
    ('the little explorer', 'stem', 'map makers · india · japan · thailand', 'journey around the world, passport in hand.', '4 courses', 'globe'),
]
SUBJECTS = [("art","🎨 art"),("language","📖 language & literature"),("stem","🔬 stem & discovery")]

ICONS = {
 "palette": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M16 6a10 10 0 100 20c1.4 0 2-1 2-2s-.9-1.5-.9-2.6c0-1 .9-1.6 2-1.6h1.2A4.8 4.8 0 0025 15c0-4.4-4-9-9-9z'/><circle cx='11.5' cy='14' r='1.1' fill='ACC' stroke='none'/><circle cx='16' cy='11.5' r='1.1' fill='ACC' stroke='none'/><circle cx='20.5' cy='14' r='1.1' fill='ACC' stroke='none'/></svg>",
 "brush": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M21 5l6 6-11 11-6-6z'/><path d='M12 19c-3 0-5 2-5 6 4 0 6-2 6-5'/></svg>",
 "scissors": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><circle cx='9' cy='9' r='3'/><circle cx='9' cy='23' r='3'/><path d='M11.5 11 25 23M25 9 11.5 21'/></svg>",
 "book": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M16 9c-2.4-1.7-5.4-2.1-8-1.9v13.8c2.6-.2 5.6.2 8 1.9 2.4-1.7 5.4-2.1 8-1.9V7.1c-2.6-.2-5.6.2-8 1.9z'/><path d='M16 9v13.8'/></svg>",
 "pen": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M6 26l1.5-5L20 8.5 23.5 12 11 24.5z'/><path d='M18 10.5l3.5 3.5'/></svg>",
 "mic": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><rect x='13' y='5' width='6' height='13' rx='3'/><path d='M9 15a7 7 0 0014 0M16 22v4M12 27h8'/></svg>",
 "gear": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><circle cx='16' cy='16' r='3.6'/><path d='M16 5.5v3.2M16 23.3v3.2M5.5 16h3.2M23.3 16h3.2M8.4 8.4l2.3 2.3M21.3 21.3l2.3 2.3M23.6 8.4l-2.3 2.3M10.7 21.3l-2.3 2.3'/></svg>",
 "bolt": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M17 4l-8 15h6l-1 9 9-16h-6z'/></svg>",
 "atom": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><circle cx='16' cy='16' r='2.4'/><ellipse cx='16' cy='16' rx='11' ry='4.5'/><ellipse cx='16' cy='16' rx='11' ry='4.5' transform='rotate(60 16 16)'/><ellipse cx='16' cy='16' rx='11' ry='4.5' transform='rotate(120 16 16)'/></svg>",
 "ruler": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><rect x='5' y='12' width='22' height='8' rx='1.5'/><path d='M9 12v3M13 12v4M17 12v3M21 12v4'/></svg>",
 "globe": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><circle cx='16' cy='16' r='11'/><path d='M5 16h22M16 5c3.2 3 3.2 19 0 22M16 5c-3.2 3-3.2 19 0 22'/></svg>",
 "leaf": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M16 27V13'/><path d='M16 15c0-4 3.2-7 8-7 0 4-3.2 7-8 7z'/><path d='M16 19.5c0-3.4-2.6-6-6.6-6 0 3.4 2.6 6 6.6 6z'/></svg>",
 "chess": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M12 27h8M13 27c0-4 2-5 2-8M19 27c0-4-2-5-2-8'/><circle cx='16' cy='11' r='3.2'/><path d='M13 15h6l-1 4h-4z'/></svg>",
 "bulb": "<svg viewBox='0 0 32 32' fill='none' stroke='ACC' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M11 19a6.5 6.5 0 1110 0c-1 1.1-1.6 2.2-1.6 3.4h-6.8c0-1.2-.6-2.3-1.6-3.4z'/><path d='M13 26h6M14 23.2h4'/></svg>",
}
FLIP_ICON = "<svg viewBox='0 0 24 24' fill='none' stroke='#F25E35' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M3 11a9 9 0 0115-5.7L21 8'/><path d='M21 4v4h-4'/><path d='M21 13a9 9 0 01-15 5.7L3 16'/><path d='M3 20v-4h4'/></svg>"
def card(c):
    title, sub, details, subj, strand, ages, days, ikey, slug = c
    acc, tint = CAT[subj]
    photo = ib(f"{PH}/{slug}.png") if slug else None
    if photo:
        media = f"<div class='tmedia'><img src='{photo}'></div>"
    else:
        media = f"<div class='tmedia ic' style='background:{tint}'>{ICONS[ikey].replace('ACC', acc)}</div>"
    ages_c = "".join(f"<span class='age'>{a}</span>" for a in ages)
    return f"""<article class='card' data-ages='{" ".join(ages)}' data-subj='{subj}'><div class='tin'>
      <div class='tf'><span class='flipbtn'>{FLIP_ICON}</span>{media}<div class='tfoot'><div class='tchips'><span class='subj' style='background:{acc}'>{subj}</span>{ages_c}<span class='days'>{days} days</span></div><h3>{title}</h3><p class='tsubf'>{sub}</p><span class='fliphint'>tap for details</span></div></div>
      <div class='tb' style='background:{tint}'><span class='flipbtn'>{FLIP_ICON}</span><div><h4>{title}</h4><p class='tsub'>{sub}</p><p class='tdet'>{details}</p><p class='tbuild'>💛 builds <b>curiosity, confidence &amp; empathy</b></p></div><button class='book' onclick='event.stopPropagation();openBook()'>register interest →</button></div>
    </div></article>"""

def catalog():
    out = ""
    for key, label in SUBJECTS:
        cs = [c for c in C if c[3] == key]
        if not cs: continue
        acc, _ = CAT[key]
        strands = []
        for c in cs:
            if c[4] not in strands: strands.append(c[4])
        inner = ""
        for st in strands:
            scs = [c for c in cs if c[4] == st]
            inner += f"<div class='strand'><h4 class='strandh'>{st}</h4><div class='grid'>{''.join(card(c) for c in scs)}</div></div>"
        out += f"<div class='subject' data-subj='{key}'><h3 class='subjh' style='color:{acc}'>{label}</h3>{inner}</div>"
    return out
MEDAL = "<svg viewBox='0 0 24 24' fill='none' stroke='#F25E35' stroke-width='1.7' stroke-linecap='round' stroke-linejoin='round'><circle cx='12' cy='9' r='5'/><path d='M9 13.4 7.5 21l4.5-2.6L16.5 21 15 13.4'/></svg>"
BOOKICON = "<svg viewBox='0 0 24 24' fill='none' stroke='#F25E35' stroke-width='1.7' stroke-linecap='round' stroke-linejoin='round'><path d='M5 4h8a2 2 0 012 2v14H7a2 2 0 01-2-2V4z'/><path d='M5 4v14'/></svg>"
def bundles():
    out = ""
    for name, subj, items, promise, tag, ikey in BUNDLES:
        acc, tint = CAT[subj]
        icon = ICONS[ikey].replace("ACC", acc)
        out += f"""<div class='bundle' onclick='openBook()'>
          <div class='bbadge'>{icon}</div>
          <div class='binfo'><h4>{name}<span class='btag'>{tag}</span></h4><div class='bitems'>{items}</div></div>
        </div>"""
    return out

LONGTERM = [
 ('public speaking', 'turning nervous moments into confident expression — at home, in class and on stage.', 'speaking', '5–12', ['content & structure', 'vocal skills', 'body language'], ['sentence chain', 'volume toss', 'make them laugh', 'speech-a-palooza'], 'weekly · ongoing', 'from ₹3,000/mo', 'learned through the <b>oh. public speaking games™</b> — with regular showcases.', 'longterm-speaking', 'mic', '50% 18%', 'game-ps'),
 ('art & design', "art isn't a talent test — it's a learnable skill and a way to express who you are.", 'art', '5–12', ['lines & texture', 'shape & form', 'colour & painting', 'composition'], ['colour flip', 'shape fusion', 'art-venture'], 'weekly · ongoing', 'from ₹3,000/mo', 'every session: <b>art gym</b> (warm-up) → <b>art games</b> → <b>artiverse</b> (make &amp; take home).', 'longterm-art', 'palette', '50% 40%', 'game-art'),
 ('robotics', 'build real machines with real materials — and learn to think like an inventor.', 'stem', '5–12', ['building', 'knowing the machine', 'data & maths', 'problem-solving'], ['see-saw', 'crane', 'copter', 'tow truck'], 'weekly · ongoing', 'from ₹4,000/mo', '<b>model manuals</b> + a hands-on <b>experiment lab</b> — load, balance, force &amp; speed.', 'longterm-stem', 'gear', '55% 28%', 'game-rob'),
 ('chess', 'from first moves to tournament play — think ahead, stay calm & win with a plan.', 'stem', '5–12', ['visualisation', 'planning ahead', 'calm under pressure'], ['the pawn game', 'knight’s-tour', 'capture-all', 'checkmate-in-one'], 'weekly · ongoing', 'tentative · from ₹3,000/mo', 'guided <b>mini-games</b> &amp; <b>puzzle ladders</b> → friendly tournaments.', 'longterm-chess', 'chess', '50% 30%', 'game-chess'),
]
def longterm():
    out = ""
    for name, tag, subj, ages, levels, skills, fmt, price, method, slug, ikey, objpos, backimg in LONGTERM:
        acc, tint = CAT[subj]
        photo = ib(f"{PH}/{slug}.png") if slug else None
        if photo:
            med = f"<div class='lmedia'><img src='{photo}' style='object-position:{objpos}'></div>"
        else:
            med = f"<div class='lmedia ic' style='background:{tint}'>{ICONS[ikey].replace('ACC', acc)}</div>"
        skl = "".join(f"<span>{l}</span>" for l in levels)
        sks = "".join(f"<span>{sk}</span>" for sk in skills)
        gp = ib(f"{PH}/{backimg}.png") if backimg else None
        game = f"<div class='lgame'><img src='{gp}'></div>" if gp else ""
        out += f"""<div class='lcard' style='--acc:{acc}'><div class='lin'>
          <div class='lfront'><span class='flipbtn'>{FLIP_ICON}</span>{med}
            <div class='lfbody'><span class='subj' style='background:{acc}'>ongoing course</span><h3>{name}</h3><p class='ltag'>{tag}</p><div class='lfmt'>{fmt} · ages {ages} · {price}</div><button class='book' onclick='event.stopPropagation();openEnquire()'>enquire →</button><span class='fliphint'>↻ how it works</span></div>
          </div>
          <div class='lback' style='background:#FBF8F2'><span class='flipbtn'>{FLIP_ICON}</span>{game}
            <h4>{name}</h4>
            <div class='lmulti'>a multi-level programme</div>
            <div class='llabel'>how it works</div><p class='lmethod'>{method}</p>
            <div class='llabel'>the games</div><div class='lskills'>{sks}<span class='bmore'>&amp; many more</span></div>
            <div class='llabel'>skills</div><div class='lskills lskl'>{skl}</div>
          </div>
        </div></div>"""
    return out
FAQ = [
 ("who is openhouse at home for?", "curious children aged 5–12, learning one-to-one at home with an openhouse educator — no classroom, no screens, just your child at their own pace."),
 ("do i need to be at home during the session?", "yes — we ask that a parent or a trusted adult is at home the whole time. your child is never alone with the educator. you don't have to sit in the session, but you're always welcome to."),
 ("can i sit with my child during the class?", "of course — many parents watch the first session or two. we only ask that you let your child lead: the learning is theirs, and children open up most when it feels like their own space."),
 ("what are the timings?", "you pick a slot that suits your family — mornings, after school, or weekends — and we settle on a regular weekly time. each session is 60–90 minutes."),
 ("how many sessions is a course?", "most courses are 4, 6 or 8 sessions. they're self-paced — one a day, or spread across the week, whatever works for you."),
 ("what if we're running late?", "no problem — just message your educator. we'll use the time we have and, where we can, still finish the day's plan."),
 ("what if we need to cancel or reschedule?", "life happens. let us know at least 24 hours ahead and we'll move the session to another slot at no cost."),
 ("what if my child misses a session or falls behind?", "there's no pressure to keep up — courses are self-paced. a missed session is simply rescheduled, and the educator adjusts to your child's pace."),
 ("are the educators trained and safe?", "yes — every openhouse educator is trained in our play-based method and background-checked, and a parent or adult is always at home during the session."),
 ("do we need to buy anything?", "some courses come with a ready-to-use openhouse playkit you can buy — everything your child needs, delivered to your door. others use simple materials you already have at home."),
 ("what will my child actually learn?", "every course lists its goals — the real skill your child takes away, and how it grows their curiosity, confidence and empathy."),
]

FAQ_HTML = "".join(
    '<div class="q" onclick="this.classList.toggle(\'open\')"><div class="qh">' + q + '<span class="plus">+</span></div><div class="qa">' + a + '</div></div>'
    for q, a in FAQ)
HTML = f"""<!DOCTYPE html><html lang='en'><head><meta charset='UTF-8'><meta name='viewport' content='width=device-width, initial-scale=1'>
<title>openhouse at home</title>
<style>@font-face{{font-family:'Gochi Hand';src:url(data:font/woff2;base64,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) format('woff2')}}
@font-face{{font-family:'AvD';src:url(data:font/ttf;base64,{fb('AvenirNextRoundedStd-Demi.ttf')}) format('truetype')}}
@font-face{{font-family:'AvM';src:url(data:font/ttf;base64,{fb('AvenirNextRoundedStd-Med.ttf')}) format('truetype')}}
@font-face{{font-family:'AvR';src:url(data:font/ttf;base64,{fb('AvenirNextRoundedStd-Reg.ttf')}) format('truetype')}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'AvR',sans-serif;color:{INK};background:#fff;line-height:1.5}}
b{{font-family:'AvD';font-weight:normal}} h1,h2,h3,h4{{font-family:'AvD';font-weight:normal;text-transform:lowercase;line-height:1.05}}
.wrap{{max-width:1160px;margin:0 auto;padding:0 24px}}
nav{{position:sticky;top:0;z-index:40;background:{CREAM};border-bottom:1px solid #eaded0}}
nav .wrap{{display:flex;align-items:center;justify-content:space-between;height:66px}}
nav .lg{{height:36px}} nav .links a{{font-family:'AvM';color:{INK};text-decoration:none;margin-left:24px;font-size:14.5px;cursor:pointer}}
nav .cta{{background:{CORAL};color:#fff;font-family:'AvD';padding:9px 18px;border-radius:22px;text-decoration:none;margin-left:24px;cursor:pointer}}
.hero{{background:{CREAM};padding:60px 0 66px}} .hero .wrap{{display:grid;grid-template-columns:1.05fr .95fr;gap:44px;align-items:center}}
.hero .tag{{font-family:'AvM';color:{INK};font-size:21px;margin:12px 0 0}} .hero h1 .ah{{color:{CORAL}}}
.hero h1{{font-size:52px;letter-spacing:-1px}} .hero p.sub{{font-size:19px;color:{MUTE};margin:18px 0 26px;max-width:520px}}
.hero .btns button{{font-family:'AvD';border:none;border-radius:26px;padding:13px 26px;margin-right:12px;cursor:pointer;font-size:15px}}
.hero .btns .p{{background:{CORAL};color:#fff}} .hero .btns .s{{background:#fff;color:{INK};border:2px solid #e3d6c4}}
.hero .noscreen{{display:block;margin-top:22px;font-family:'Gochi Hand',cursive;font-size:27px;color:{CORAL}}}
.hero .cap{{display:inline-block;background:rgba(242,94,53,0.20);color:#2C2B28;font-family:'AvD';border-radius:22px;padding:5px 18px;margin-top:12px;line-height:1.25}}
.hero .art{{border-radius:22px;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.14);transform:rotate(1.2deg)}} .hero .art img{{width:100%;display:block}}
.feat{{padding:34px 0;border-bottom:1px solid #f0e7d8}} .feat .row{{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;text-align:center}}
.feat .f .ic{{height:30px}} .feat .f .ic svg{{height:30px;width:auto}} .feat .f b{{display:block;font-family:'AvD';font-size:16px;margin-top:4px}} .feat .f span{{color:{MUTE};font-size:13.5px}}
.sec{{padding:60px 0}} .sec.alt{{background:{CREAM}}} h2.h{{font-size:36px;text-align:center}} .lead{{text-align:center;color:{MUTE};max-width:680px;margin:10px auto 34px;font-size:17px}}
.method{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}} .m{{background:#fff;border:1px solid #eee;border-radius:18px;padding:26px}} .m .ic svg{{height:36px;width:auto}} .m h4{{font-size:20px;margin:14px 0 8px}} .m p{{color:{MUTE};font-size:15px}}
/* educator */
.edu{{background:{INK};color:#fff;border-radius:22px;padding:40px;display:grid;grid-template-columns:1.2fr .8fr;gap:34px;align-items:center}}
.edu h2{{font-size:32px;color:#fff}} .edu p{{color:#e9e2d6;font-size:16px;margin-top:12px}} .edu ul{{margin-top:16px;color:#e9e2d6;font-size:15px;padding-left:18px}} .edu li{{margin-bottom:7px}}
.edu .box{{background:#fff;color:{INK};border-radius:16px;padding:26px;text-align:center}} .edu .box b{{font-family:'AvD';font-size:19px}} .edu .box p{{color:{MUTE};font-size:14px;margin:8px 0 16px}}
.edu .box button{{background:{CORAL};color:#fff;font-family:'AvD';border:none;border-radius:24px;padding:12px 22px;cursor:pointer}}
/* catalogue */
.toggle{{display:flex;justify-content:center;gap:10px;margin-bottom:14px}} .toggle button{{font-family:'AvD';font-size:16px;text-transform:lowercase;border:2px solid #e3d6c4;background:#fff;color:{INK};border-radius:26px;padding:10px 26px;cursor:pointer}} .toggle button.on{{background:{CORAL};color:#fff;border-color:{CORAL}}}
.filters{{display:flex;justify-content:center;flex-wrap:wrap;gap:8px;margin-bottom:30px}} .filters button{{font-family:'AvM';font-size:13px;text-transform:lowercase;border:1px solid #e3d6c4;background:#fff;color:{MUTE};border-radius:20px;padding:6px 14px;cursor:pointer}} .filters button.on{{background:{INK};color:#fff;border-color:{INK}}}
.subject{{margin-bottom:40px}} .subjh{{font-size:24px;margin-bottom:16px}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}}
.card{{border:1px solid #ece3d2;border-radius:18px;overflow:hidden;background:#fff;display:flex;flex-direction:column;transition:transform .18s ease,box-shadow .18s ease}} .card:hover{{transform:translateY(-4px);box-shadow:0 14px 32px rgba(44,43,40,.10)}} .card:hover .cmedia img{{transform:scale(1.04)}} .cmedia img{{transition:transform .3s ease}}
.cmedia{{aspect-ratio:4/3;overflow:hidden}} .cmedia img{{width:100%;height:100%;object-fit:cover;object-position:center 32%}} .cmedia.noimg{{display:flex;align-items:center;justify-content:center}} .cmedia.noimg span{{font-family:'AvD';color:#b7ac98}}
.cbody{{padding:18px;display:flex;flex-direction:column;flex:1}}
.ctop{{display:flex;align-items:center;gap:6px;margin-bottom:9px;flex-wrap:wrap}} .subj{{font-family:'AvD';color:#fff;font-size:11px;padding:3px 10px;border-radius:14px}} .age{{font-family:'AvD';font-size:11px;color:{MUTE};border:1px solid #e3d6c4;border-radius:14px;padding:2px 9px}} .days{{margin-left:auto;font-family:'AvM';font-size:12px;color:{MUTE}}}
.card h3{{font-size:20px;margin-bottom:6px}} .blurb{{color:{MUTE};font-size:14px}} .inside{{font-size:12px;color:#9a8f7c;margin-top:8px;font-family:'AvM'}}
.goals{{margin-top:14px;border-top:1px dashed #ece3d2;padding-top:12px}} .goals .glabel{{font-family:'AvD';font-size:10px;text-transform:lowercase;color:#b08a3c;margin-bottom:6px}}
.goals .g{{display:flex;gap:8px;font-size:12.5px;margin-bottom:6px;line-height:1.35}} .goals .g span{{flex:none}} .goals .g b{{font-family:'AvD'}}
.book{{margin-top:14px;background:{CREAM};color:{INK};border:1.5px solid #e3d6c4;font-family:'AvD';border-radius:22px;padding:9px;cursor:pointer;font-size:13.5px}} .book:hover{{background:{CORAL};color:#fff;border-color:{CORAL}}}
/* bundles */
.bundles{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:8px}} .bundle{{border-radius:18px;padding:24px;position:relative;cursor:pointer;transition:transform .18s ease,box-shadow .18s ease}} .bundle:hover{{transform:translateY(-4px);box-shadow:0 14px 30px rgba(44,43,40,.11)}} .bbadge{{position:absolute;top:18px;right:18px;width:52px;height:52px;border-radius:50%;background:#fff;border:2.5px solid;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 10px rgba(44,43,40,.10)}} .bbadge svg{{width:27px;height:27px}} .btag{{display:inline-block;color:#fff;font-family:'AvD';font-size:11px;padding:3px 10px;border-radius:14px;margin-bottom:10px}} .bundle h4{{font-size:22px;max-width:74%}} .bitems{{font-family:'AvM';font-size:13.5px;color:{INK};margin:8px 0}} .bprom{{color:{MUTE};font-size:14px}} .bearn{{margin-top:14px;padding-top:12px;border-top:1px dashed rgba(44,43,40,.16);font-size:12.5px;color:{INK}}} .bearn .perk{{display:flex;align-items:center;gap:8px;margin-bottom:6px}} .bearn .perk:last-child{{margin-bottom:0}} .bearn .perk svg{{width:16px;height:16px;flex:none}} .bearn b{{font-family:'AvD'}}
.why{{background:{INK};color:#fff}} .why .lead{{color:#e9e2d6}} .why h2{{color:#fff}}
.faq{{max-width:760px;margin:0 auto}} .q{{border-bottom:1px solid #eee;padding:16px 2px;cursor:pointer}} .q .qh{{font-family:'AvD';font-size:17px;display:flex;justify-content:space-between;gap:16px;align-items:baseline;transition:color .18s ease}} .q:hover .qh{{color:{CORAL}}} .q .qa{{color:{MUTE};font-size:15px;max-height:0;overflow:hidden;opacity:0;margin-top:0;transition:max-height .3s ease,opacity .3s ease,margin-top .3s ease}} .q.open .qa{{max-height:340px;opacity:1;margin-top:10px}} .q .plus{{color:{CORAL};font-size:22px;line-height:1;flex:none;transition:transform .25s ease}} .q.open .plus{{transform:rotate(45deg)}}
footer{{position:relative;background:{CORAL};color:#fff;padding:112px 0 58px;margin-top:48px}} footer .fwave{{position:absolute;top:-1px;left:0;width:100%;height:58px;display:block}} footer .fh{{font-family:'AvD';font-weight:normal;font-size:34px;line-height:1.04;color:#fff;margin:0 0 22px}} footer .fblurb{{max-width:600px;line-height:1.66;font-size:15.5px;color:#fff;margin-bottom:36px}} footer .fcontact a{{display:flex;align-items:center;gap:13px;color:#fff;text-decoration:none;font-family:'AvD';font-size:16px;margin-bottom:17px}} footer .fcontact svg{{width:22px;height:22px;flex:none}} footer .flinks{{margin-top:30px}} footer .flinks a{{display:block;color:#fff;text-decoration:underline;text-underline-offset:3px;font-family:'AvD';font-size:15px;margin-bottom:13px;cursor:pointer}}
/* modal */
.overlay{{position:fixed;inset:0;background:rgba(20,18,16,.55);display:none;align-items:center;justify-content:center;z-index:60;padding:20px}} .overlay.show{{display:flex}}
.modal{{background:#fff;border-radius:22px;max-width:440px;width:100%;padding:34px;text-align:center;position:relative}} .modal .x{{position:absolute;top:14px;right:18px;font-size:22px;color:{MUTE};cursor:pointer;font-family:'AvD'}}
.modal .price{{font-family:'AvD';font-size:40px;color:{CORAL}}} .modal .price small{{font-size:15px;color:{MUTE};font-family:'AvM'}} .modal h3{{font-size:24px;margin:6px 0 10px}} .modal p{{color:{MUTE};font-size:15px}}
.modal .eoi{{background:{CREAM};border-radius:14px;padding:14px;margin:18px 0;font-size:13.5px;color:{INK}}} .modal .eoi b{{color:{CORAL}}}
.modal input{{width:100%;border:1.5px solid #e3d6c4;border-radius:12px;padding:12px;font-family:'AvR';font-size:15px;margin-bottom:10px}}
.modal .go{{width:100%;background:{CORAL};color:#fff;font-family:'AvD';border:none;border-radius:24px;padding:13px;font-size:16px;cursor:pointer}}
.protobadge{{position:fixed;bottom:14px;right:14px;background:{INK};color:#fff;font-family:'AvM';font-size:12px;padding:7px 13px;border-radius:16px;opacity:.85;z-index:30}}
@media(max-width:900px){{.hero .wrap,.feat .row,.method,.grid,.bundles,.edu,footer .wrap{{grid-template-columns:1fr}} .hero h1{{font-size:38px}}}}

/* flip tiles + tabs + long-term cards */
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(215px,1fr));gap:16px}}
.card{{background:none;border:none;padding:0;height:322px;perspective:1200px;cursor:pointer}}
.card:hover{{transform:none;box-shadow:none}}
.tin{{position:relative;width:100%;height:100%;transition:transform .55s cubic-bezier(.4,.1,.2,1);transform-style:preserve-3d}}
.card.flipped .tin{{transform:rotateY(180deg)}}
.tf,.tb{{position:absolute;inset:0;-webkit-backface-visibility:hidden;backface-visibility:hidden;border:1px solid #ece3d2;border-radius:18px;overflow:hidden;background:#fff;display:flex;flex-direction:column}}
.tmedia{{flex:1;min-height:0;overflow:hidden}} .tmedia img{{width:100%;height:100%;object-fit:cover;object-position:center 32%}}
.tmedia.ic{{display:flex;align-items:center;justify-content:center}} .tmedia.ic svg{{width:58px;height:58px}}
.tfoot{{padding:13px 15px}} .tchips{{display:flex;gap:5px;align-items:center;margin-bottom:7px;flex-wrap:wrap}}
.tf h3{{font-size:18px;line-height:1.08}} .fliphint{{display:block;margin-top:7px;font-family:'AvM';font-size:11px;color:{MUTE}}}
.tb{{transform:rotateY(180deg);padding:18px;justify-content:space-between}}
.tb h4{{font-size:17px;margin-bottom:6px}} .tsub{{font-size:13px;color:{INK};line-height:1.4;margin-bottom:9px}} .tlearn{{font-size:12px;color:{MUTE};line-height:1.35}}
.strand{{margin-bottom:26px}} .strandh{{font-size:14px;color:{MUTE};margin-bottom:12px;font-family:'AvM'}}
.ttabs{{display:flex;justify-content:center;gap:8px;margin:24px 0 26px}} .ttabs button{{font-family:'AvD';font-size:15px;border:2px solid #e3d6c4;background:#fff;color:{INK};border-radius:24px;padding:9px 22px;cursor:pointer}} .ttabs button.on{{background:{INK};color:#fff;border-color:{INK}}}
.vsub{{text-align:center;max-width:640px;margin:0 auto 20px}}
.longgrid{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}}
.lcard{{border:1px solid #ece3d2;border-radius:20px;padding:26px;background:#fff;display:flex;flex-direction:column}}
.lcard .subj{{align-self:flex-start;margin-bottom:12px}} .lcard h3{{font-size:25px;margin-bottom:6px}} .lcard .ltag{{color:{MUTE};font-size:14px;font-style:italic;margin-bottom:16px}}
.lcard .llabel{{font-family:'AvD';font-size:11px;color:var(--acc);margin-bottom:6px}}
.lcard .llev{{list-style:none;margin:0 0 16px}} .lcard .llev li{{font-size:13.5px;padding:6px 0 6px 18px;position:relative;border-bottom:1px dashed #f0e8d8}} .lcard .llev li:before{{content:'';position:absolute;left:0;top:12px;width:7px;height:7px;border-radius:50%;background:var(--acc)}}
.lcard .lskills{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px}} .lcard .lskills span{{font-family:'AvM';font-size:11.5px;padding:3px 9px;border-radius:12px}}
.lcard .lfmt{{font-family:'AvM';font-size:12.5px;color:{MUTE};margin-bottom:16px}} .lcard .book{{margin-top:auto}}
@media(max-width:900px){{.longgrid{{grid-template-columns:1fr}}}}

/* long-term flip cards + tile tweaks */
.card{{height:340px}} .tb{{overflow-y:auto}} .tdet{{font-size:11.5px;color:{INK};line-height:1.45;margin-top:2px}}
.lcard{{height:560px;perspective:1400px;border:none;padding:0;background:none;cursor:pointer}}
.lin{{position:relative;width:100%;height:100%;transition:transform .6s cubic-bezier(.4,.1,.2,1);transform-style:preserve-3d}}
.lcard.flipped .lin{{transform:rotateY(180deg)}}
.lfront,.lback{{position:absolute;inset:0;-webkit-backface-visibility:hidden;backface-visibility:hidden;border:1px solid #ece3d2;border-radius:20px;overflow:hidden;background:#fff;display:flex;flex-direction:column}}
.lmedia{{height:220px;overflow:hidden}} .lmedia img{{width:100%;height:100%;object-fit:cover;object-position:center 30%}}
.lfbody{{padding:22px 22px 0;display:flex;flex-direction:column;flex:1}}
.lfbody .subj{{align-self:flex-start;margin-bottom:10px}} .lfbody h3{{font-size:24px;margin-bottom:6px}} .lfbody .ltag{{color:{MUTE};font-size:13.5px;font-style:italic;margin-bottom:14px;line-height:1.4}}
.lfbody .lfmt{{font-family:'AvM';font-size:12.5px;color:{MUTE};margin-bottom:16px}} .lfbody .book{{margin-top:auto}} .lfbody .fliphint{{text-align:center;margin-top:11px}}
.lback{{transform:rotateY(180deg);padding:24px;overflow-y:auto}}
.lback h4{{font-size:20px;margin-bottom:2px}}
.lback .llabel{{font-family:'AvD';font-size:11px;color:var(--acc);margin:14px 0 6px}}
.lback .llev{{list-style:none;margin:0}} .lback .llev li{{font-size:13px;padding:5px 0 5px 16px;position:relative}} .lback .llev li:before{{content:'';position:absolute;left:0;top:10px;width:6px;height:6px;border-radius:50%;background:var(--acc)}}
.lback .lmethod{{font-size:12.5px;color:{INK};line-height:1.5}} .lback .lmethod b{{font-family:'AvD'}}
.lback .lskills{{display:flex;flex-wrap:wrap;gap:6px;margin-top:14px}} .lback .lskills span{{font-family:'AvM';font-size:11.5px;padding:3px 9px;border-radius:12px;background:#fff}}

/* uniform off-white bundles + long-card icon tile */
.bundle{{background:#FBF7EF!important;cursor:pointer}}
.bbadge{{border-color:#e8dfce!important}}
.btag{{background:none!important;color:{MUTE}!important;font-family:'AvM'!important;padding:0!important;font-size:11.5px;letter-spacing:.3px}}
.lmedia.ic{{display:flex;align-items:center;justify-content:center}} .lmedia.ic svg{{width:78px;height:78px}}
.flipbtn{{position:absolute;top:11px;right:11px;width:30px;height:30px;border-radius:50%;background:rgba(255,255,255,.94);box-shadow:0 2px 7px rgba(44,43,40,.16);display:flex;align-items:center;justify-content:center;z-index:3;pointer-events:none}} .flipbtn svg{{width:15px;height:15px}}
.lcard{{height:600px}} .lmedia{{height:242px}} .lback .lmethod{{font-size:13px}}
.tmedia.cover{{display:flex;align-items:center;justify-content:center;padding:12px}} .tmedia.cover img{{width:auto;height:100%;max-width:100%;object-fit:contain;box-shadow:0 4px 12px rgba(0,0,0,.20);border-radius:3px}}
.lgame{{height:120px;border-radius:12px;overflow:hidden;margin-bottom:14px;border:1px solid rgba(0,0,0,.06)}} .lgame img{{width:100%;height:100%;object-fit:cover;object-position:center}}
/* compact bundles */
.bundles{{grid-template-columns:repeat(4,1fr)!important;gap:14px}}
.bundle{{padding:17px 15px;border-radius:16px}}
.bundle .bbadge{{width:38px;height:38px;top:13px;right:13px}} .bundle .bbadge svg{{width:19px;height:19px}}
.bundle h4{{font-size:16.5px;max-width:78%;line-height:1.12}}
.bundle .bitems{{font-size:11px;margin:6px 0;line-height:1.35}}
.bundle .bprom{{font-size:11.5px;line-height:1.35}}
.bundle .btag{{font-size:10.5px;margin-bottom:8px}}
@media(max-width:900px){{.bundles{{grid-template-columns:repeat(2,1fr)!important}}}}
.lback{{border:2px solid {CORAL}!important}} .tbuild{{font-size:11.5px;color:{INK};margin-top:9px;line-height:1.3}} .tbuild b{{font-family:'AvD'}}
.tf h3{{margin-bottom:3px}} .tsubf{{font-size:11.5px;color:{MUTE};line-height:1.32;margin-bottom:5px}}
.lcard{{height:462px!important}} .lmedia{{height:272px!important}} .lfbody{{padding:18px 22px}} .lfbody .book{{margin-top:14px}} .lfbody .fliphint{{margin-top:8px}} .lgame{{height:86px!important;margin-bottom:10px}} .lback{{padding:20px 22px}} .lback h4{{font-size:19px;margin-bottom:2px}} .lback .llabel{{margin:10px 0 5px}} .lback .lmethod{{font-size:12.5px}}
.lgame{{height:120px!important;background:#fff;padding:5px;display:flex;align-items:center;justify-content:center}} .lgame img{{width:100%;height:100%;object-fit:contain!important}} .lmulti{{display:inline-block;font-family:'AvD';font-size:11.5px;color:{CORAL};border:1px solid {CORAL};border-radius:12px;padding:2px 11px;margin:3px 0 4px}}
.bundles{{grid-template-columns:repeat(2,1fr)!important;gap:12px!important;margin-top:6px}} .bundle{{display:flex!important;align-items:center;gap:14px;padding:12px 15px!important;background:#FBF7EF!important;border-radius:14px;cursor:pointer;transition:transform .15s ease,box-shadow .15s ease}} .bundle:hover{{transform:translateY(-2px);box-shadow:0 8px 20px rgba(44,43,40,.08)}} .bundle .bbadge{{position:static!important;top:auto;right:auto;width:42px;height:42px;flex:none;border:2px solid #e8dfce!important}} .bundle .bbadge svg{{width:22px;height:22px}} .bundle .binfo{{min-width:0;flex:1}} .bundle h4{{font-size:15px!important;margin:0 0 3px!important;max-width:none!important;line-height:1.15;display:flex;align-items:baseline;gap:9px;flex-wrap:wrap}} .bundle .btag{{font-size:10px!important;color:{MUTE}!important;font-family:'AvM'!important;letter-spacing:.2px;background:none!important;padding:0!important}} .bundle .bitems{{font-size:11px!important;color:{MUTE};margin:0!important;line-height:1.3;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}} @media(max-width:760px){{.bundles{{grid-template-columns:1fr!important}}}}
.tf,.tb{{border:none!important;box-shadow:0 2px 10px rgba(44,43,40,.09)}} .tmedia img{{object-fit:cover!important}}
.bmore{{align-self:center;font-size:11px;color:{MUTE};font-family:'AvM'}} .lskl span{{background:#fff!important;border:1px solid var(--acc)!important;color:var(--acc)!important}}

/* ---- mobile / narrow ---- */
@media(max-width:820px){{
  #doodleWrap{{display:none!important}}
  .wrap{{padding:0 16px}}
  .hero{{padding:34px 0 42px}} .hero h1{{font-size:34px;letter-spacing:-.5px}} .hero p.sub{{font-size:16px}} .hero .tag{{font-size:18px}}
  .sec{{padding:40px 0}}
  .method{{grid-template-columns:1fr}} .feat .row{{grid-template-columns:1fr}}
  .grid{{grid-template-columns:1fr!important}}
  .longgrid{{grid-template-columns:1fr!important}}
  .bundles{{grid-template-columns:1fr!important}}
  .edu{{grid-template-columns:1fr!important}}
  h2.h,.sec .h{{font-size:26px}}
}}
@media(max-width:560px){{
  nav .links a:not(.cta){{display:none}}
  .hero .btns .s{{display:none}}
}}
@media(max-width:480px){{
  .hero h1{{font-size:30px}}
  .card{{height:360px}}
}}
</style></head><body>

<nav><div class='wrap'><img class='lg' src='{logo(LOGO_CORAL)}' alt='openhouse'>
  <div class='links'><a onclick="jump('method')">the method</a><a onclick="jump('courses')">courses</a><a onclick='openEdu()'>become an educator</a><a class='cta' onclick='openBook()'>register interest</a></div></div></nav>

<header class='hero'><div class='wrap'><div>
  <h1>openhouse<span class='ah'> · at home</span></h1>
  <p class='tag'>raising curious kids, together.</p>
  <p class='sub'><b>play-based</b> learning courses for the modern child —<br>screen-free learning time.</p>
  <div class='btns'><button class='p' onclick="jump('courses')">explore courses</button><button class='s' onclick='openBook()'>register interest</button></div>
  <div class='noscreen'>no more “i'm bored.”</div>
</div><div class='art'><img src='{ib(f"{PH}/stem-building-blocks.png", 900)}' alt='children building together at home'></div></div></header>

<section class='feat'><div class='wrap'><div class='row'>
  <div class='f'><div class='ic'><svg viewBox='0 0 32 32' fill='none' stroke='#F25E35' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><circle cx='16' cy='9' r='5'/><path d='M6 28c0-6 4-10 10-10s10 4 10 10'/></svg></div><b>ages 5 to 12</b><span>courses for 5–8 and 8–12</span></div>
  <div class='f'><div class='ic'><svg viewBox='0 0 32 32' fill='none' stroke='#F25E35' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><circle cx='16' cy='16' r='12'/><path d='M16 9v7l5 3'/></svg></div><b>60–90 minutes</b><span>a session · courses run 4, 6 or 8 sessions</span></div>
  <div class='f'><div class='ic'><svg viewBox='0 0 32 32' fill='none' stroke='#F25E35' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><circle cx='11' cy='12' r='6'/><rect x='15' y='15' width='11' height='11' rx='2'/><path d='M20 5l6 9H14z'/></svg></div><b>different learning areas</b><span>art · language · stem — science, maths, geography & ecology</span></div>
  <div class='f'><div class='ic'><svg viewBox='0 0 32 32' fill='none' stroke='#F25E35' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M5 15L16 5l11 10'/><path d='M8 13v14h16V13'/></svg></div><b>in person, at home</b><span>an experienced educator, in your home</span></div>
</div></div></section>

<section class='sec'><div class='wrap'>
  <h2 class='h'>what is openhouse at home?</h2>
  <p class='lead'>openhouse brings its <b>play-based method</b> & <b>playkits</b> home — in-person, one-to-one classes with an openhouse educator. real learning, not busywork: every course is <b>active, immersive & research-backed</b>, so <b>curiosity, confidence & empathy</b> grow for real.</p>
</div></section>

<section class='sec alt' id='method'><div class='wrap'>
  <h2 class='h'>the openhouse method</h2>
  <p class='lead'>learning through play — so your child is <b>happy learning</b>.</p>
  <div class='method'>
    <div class='m'><div class='ic'><svg viewBox='0 0 32 32' fill='none' stroke='#F25E35' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><rect x='5' y='11' width='22' height='15' rx='2'/><path d='M5 16.5h22M12 11V8.5a4 4 0 018 0V11'/></svg></div><h4>learn with playkits</h4><p>whether it's a short course or an ongoing programme, learning is play-based — curated games, books and worksheets, all designed in-house by openhouse.</p></div>
    <div class='m'><div class='ic'><svg viewBox='0 0 32 32' fill='none' stroke='#F25E35' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><circle cx='16' cy='16' r='11'/><circle cx='16' cy='16' r='5.5'/><circle cx='16' cy='16' r='1.6' fill='#F25E35' stroke='none'/></svg></div><h4>learn with purpose</h4><p>every playkit is built to grow the skills that matter most — curiosity, confidence and empathy — and the play log lets you see exactly what your child is learning.</p></div>
    <div class='m'><div class='ic'><svg viewBox='0 0 32 32' fill='none' stroke='#F25E35' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><circle cx='16' cy='11' r='4.5'/><path d='M7 26c0-5 4-8.5 9-8.5s9 3.5 9 8.5'/></svg></div><h4>learn with an educator</h4><p>our educators are the heart of every session — helping your child connect, express themselves and learn joyfully, away from screens.</p></div>
  </div>
</div></section>



<section class='sec alt' id='courses'><div class='wrap'>
  <h2 class='h'>the course catalogue</h2>
  <div class='ttabs'><button data-view='limited' class='on'>limited-time courses</button><button data-view='long'>long-term courses</button></div>
  <div id='limitedView'>
    <p class='lead vsub'>short, focused courses — one real skill in a handful of sessions. tap a tile to see inside.</p>
    <div class='toggle'><button data-age='5-8' class='on'>ages 5–8</button><button data-age='8-12'>ages 8–12</button></div>
    <div class='filters' id='filters'></div>
    <div id='catalog'>{catalog()}</div>
    <h3 style='text-align:center;font-size:22px;margin:30px 0 4px'>popular bundles</h3>
    <p class='lead vsub' style='margin-top:6px'>every bundle earns a <b>badge</b> and a <b>free openhouse play workbook</b> — deeper learning, at a lower price.</p>
    <div class='bundles'>{bundles()}</div>
  </div>
  <div id='longView' style='display:none'>
    <p class='lead vsub'>our flagship courses, brought home — ongoing, weekly, one-to-one or in a tiny group. tap a card for how it works.</p>
    <div class='longgrid'>{longterm()}</div>
  </div>
</div></section>

<section class='sec'><div class='wrap'>
  <div class='edu'>
    <div><h2>become an educator at openhouse</h2>
      <p>have a hobby or skill you love — art, chess, storytelling, science? openhouse helps you turn it into <b>flexible, part-time work you own</b>, with full training & support. become an openhouse educator, on your own terms.</p>
      <ul><li>get certified in the openhouse play-based method</li><li>the NEP 2020 prescribes play-based learning — be ready for it</li><li>flexible, part-time work that fits your life</li><li>earn while you teach, close to home</li></ul>
    </div>
    <div class='box'><b>join as an educator</b><p>a quick registration — we'll share the training details.</p><button onclick='openEdu()'>register interest →</button></div>
  </div>
</div></section>

<section class='sec'><div class='wrap'><h2 class='h'>questions parents ask</h2>
  <div class='faq'>{FAQ_HTML}</div>
</div></section>

<footer>
  <svg class='fwave' viewBox='0 0 1440 58' preserveAspectRatio='none'><path fill='#fff' d='M0,0 L1440,0 L1440,25 C1320,43 1200,45 1080,32 C960,19 840,15 720,26 C600,37 480,49 360,44 C240,39 120,21 0,29 Z'/></svg>
  <div class='wrap'>
    <h2 class='fh'>about<br>openhouse</h2>
    <p class='fblurb'>openhouse is a children's learning centre in bangalore and kolkata, offering preschool, daycare, co-curricular programmes, and workshops — all under one roof. bringing global standards of learning and childcare to your neighbourhood.</p>
    <div class='fcontact'>
      <a><svg viewBox='0 0 24 24' fill='none' stroke='#fff' stroke-width='1.7'><rect x='3.5' y='3.5' width='17' height='17' rx='5'/><circle cx='12' cy='12' r='4'/><circle cx='17.2' cy='6.8' r='1.15' fill='#fff' stroke='none'/></svg>openhouse.school</a>
      <a><svg viewBox='0 0 24 24' fill='none' stroke='#fff' stroke-width='1.7'><rect x='3' y='5' width='18' height='14' rx='2.5'/><path d='M3.5 6.5l8.5 6 8.5-6'/></svg>hello@openhouse.study</a>
      <a><svg viewBox='0 0 24 24' fill='none' stroke='#fff' stroke-width='1.7' stroke-linejoin='round'><path d='M6.5 3.5h3l1.5 4.5-2 1.4a11 11 0 005 5l1.4-2 4.5 1.5v3a2 2 0 01-2.2 2A16.5 16.5 0 014.5 5.7 2 2 0 016.5 3.5z'/></svg>+91 88611 15000</a>
    </div>
    <div class='flinks'>
      <a>privacy policy</a>
      <a>terms &amp; conditions</a>
    </div>
  </div>
</footer>

<!-- book / pricing modal -->
<!-- enrol/enquiry pop-up removed for now -->
<!-- educator modal -->
<div class='overlay' id='eduM'><div class='modal'><span class='x' onclick='closeAll()'>×</span>
  <h3>become a play-based educator</h3>
  <p>train in the openhouse method and teach children near you — part-time and flexible.</p>
  <div class='eoi'>get certified · aligned to <b>NEP 2020</b> · flexible part-time work · earn while you teach.</div>
  <input placeholder='your name'><input placeholder='phone / whatsapp'>
  <button class='go' onclick='thanks(this)'>register my interest →</button>
</div></div>
<div class='protobadge'>prototype</div>

<script>
const cards=[...document.querySelectorAll('.card')], subjects=[...document.querySelectorAll('.subject')];
let age='5-8', subj='all';
const sn={{art:'🎨 art',language:'📖 language',stem:'🔬 stem',speaking:'🎤 speaking'}};
const present=[...new Set(subjects.map(s=>s.dataset.subj))];
const fbox=document.getElementById('filters');
var sc={{art:'#E4A11B',language:'#7FA968',stem:'#8E8AC9',speaking:'#5AA6CE'}};
function chipStyle(el,on){{var c=el.dataset.color; if(!c){{el.style.cssText=on?'background:#2C2B28;color:#fff;border-color:#2C2B28':'';return;}} el.style.cssText= on ? ('background:'+c+';color:#fff;border-color:'+c) : ('background:transparent;color:'+c+';border-color:'+c);}}
fbox.innerHTML="<button data-subj='all' class='on'>all</button>"+present.map(s=>`<button data-subj='${{s}}' data-color='${{sc[s]||''}}'>${{sn[s]||s}}</button>`).join('');
fbox.querySelectorAll('button').forEach(b=>chipStyle(b,b.classList.contains('on')));
function apply(){{cards.forEach(c=>{{const a=c.dataset.ages.split(' ').includes(age),s=(subj==='all'||c.dataset.subj===subj);c.style.display=(a&&s)?'':'none';}});
  document.querySelectorAll('.strand').forEach(st=>{{const v=[...st.querySelectorAll('.card')].some(c=>c.style.display!=='none');st.style.display=v?'':'none';}});
  subjects.forEach(s=>{{const v=[...s.querySelectorAll('.card')].some(c=>c.style.display!=='none');s.style.display=(v&&(subj==='all'||s.dataset.subj===subj))?'block':'none';}});}}
document.querySelectorAll('.toggle button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.toggle button').forEach(x=>x.classList.remove('on'));b.classList.add('on');age=b.dataset.age;apply();}});
fbox.querySelectorAll('button').forEach(b=>b.onclick=()=>{{fbox.querySelectorAll('button').forEach(x=>{{x.classList.remove('on');chipStyle(x,false);}});b.classList.add('on');chipStyle(b,true);subj=b.dataset.subj;apply();}});
document.querySelectorAll('.ttabs button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.ttabs button').forEach(x=>x.classList.remove('on'));b.classList.add('on');var v=b.dataset.view;document.getElementById('limitedView').style.display=(v==='limited')?'block':'none';document.getElementById('longView').style.display=(v==='long')?'block':'none';window.scrollTo({{top:document.getElementById('courses').offsetTop-70,behavior:'smooth'}});}});
document.querySelectorAll('#catalog .card').forEach(c=>c.addEventListener('click',function(e){{if(e.target.closest('.book'))return;c.classList.toggle('flipped');}}));
document.querySelectorAll('.lcard').forEach(c=>c.addEventListener('click',function(e){{if(e.target.closest('.book'))return;c.classList.toggle('flipped');}}));
function jump(id){{document.getElementById(id).scrollIntoView({{behavior:'smooth'}});}}
function openBook(){{jump('courses');}}
function openEnquire(){{jump('courses');}}
function openEdu(){{document.getElementById('eduM').classList.add('show');}}
function closeAll(){{document.querySelectorAll('.overlay').forEach(o=>o.classList.remove('show'));}}
function thanks(b){{b.textContent='thank you! we\\'ll be in touch ✨';b.style.background='#7FA968';}}
document.querySelectorAll('.overlay').forEach(o=>o.onclick=e=>{{if(e.target===o)closeAll();}});
apply();
// pricing pop-up: opens on any "book a session", and gently pops up once on first visit
if(location.hash==='#book'){{openBook();}} else {{setTimeout(openBook, 2600);}}
</script></body></html>"""

DOODLE = r"""<script>
(function(){
  var NS='http://www.w3.org/2000/svg';
  function build(){
    var old=document.getElementById('doodleWrap'); if(old) old.remove();
    var _ft=document.querySelector('footer'); var H=_ft?Math.round(_ft.offsetTop):document.documentElement.scrollHeight, W=window.innerWidth;
    var svg=document.createElementNS(NS,'svg');
    svg.id='doodleWrap';
    svg.setAttribute('width',W); svg.setAttribute('height',H);
    svg.setAttribute('viewBox','0 0 '+W+' '+H);
    svg.style.cssText='position:absolute;top:0;left:0;pointer-events:none;z-index:6;overflow:visible';
    svg.innerHTML='<defs><filter id="crayonf" x="-40%" y="-4%" width="180%" height="108%"><feTurbulence type="fractalNoise" baseFrequency="0.005 0.008" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.6"/></filter></defs>';
    if(W<980){ return; }  /* skip on narrow screens (no gutter room) */
    var baseX=Math.max(30, (W-1160)/2 - 26), amp=20, wl=330, freq=2*Math.PI/wl;
    if(baseX<24){ baseX=26; amp=14; }
    function px(y){ return baseX + amp*Math.sin(y*freq) + 8*Math.sin(y/260); }
    var seg=52;
    var d='M '+px(0)+' 0 Q '+px(seg*0.5)+' '+(seg*0.5)+' '+px(seg)+' '+seg;
    for(var y=seg;y<H;y+=seg){ d+=' T '+px(y+seg)+' '+(y+seg); }
    var path=document.createElementNS(NS,'path');
    path.setAttribute('d',d); path.setAttribute('fill','none');
    path.setAttribute('stroke','#F25E35'); path.setAttribute('stroke-width','2.8');
    path.setAttribute('stroke-linecap','round'); path.setAttribute('stroke-linejoin','round');
    path.setAttribute('filter','url(#crayonf)'); path.setAttribute('opacity','0.9');
    svg.appendChild(path); document.body.appendChild(svg);
    var len=path.getTotalLength();
    path.style.strokeDasharray=len; path.style.strokeDashoffset=len;
    path.style.transition='stroke-dashoffset 0.1s linear';
    var lastY=window.innerHeight*0.5;
    function draw(){ if(location.hash.indexOf('drawn')>=0){path.style.strokeDashoffset=0;return;} var docY=lastY+(window.scrollY||window.pageYOffset); var pr=H>0?Math.min(1,Math.max(0.02,docY/H)):1; path.style.strokeDashoffset=len*(1-pr); }
    window.__dd=draw; draw();
    document.addEventListener('mousemove',function(e){ lastY=e.clientY; draw(); },{passive:true});
  }
  window.addEventListener('load',function(){setTimeout(build,250);});
  window.addEventListener('scroll',function(){window.__dd&&window.__dd();},{passive:true});
  var rt; window.addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(build,200);});
})();
</script>"""

HTML = HTML.replace("</body>", DOODLE + "</body>")
open(f"{HERE}/index.html", "w").write(HTML)
print("wrote index.html", round(len(HTML)/1024), "KB ·", len(C), "courses ·", len(BUNDLES), "bundles")
