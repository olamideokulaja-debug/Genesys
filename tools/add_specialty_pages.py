#!/usr/bin/env python3
"""Adds the Genesys Fertility and Genesys Aesthetics pages (4 December 2026, at Olamide's word: "Upload fertility and
Aesthetic on their own page on the website under solutions"), built on genesys-patient.html's header and footer, and
puts both in the Solutions menu and footer of every page, in build.py and in sitemap.xml. Safe to run twice."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / "genesys-patient.html").read_text(encoding="utf-8")

def card(k, h, p, d):
    return f'<div class="route reveal d{d}"><div><span class="rk">{k}</span><h3>{h}</h3><p>{p}</p></div></div>'

def page(slug, title, desc, eyebrow, h1, lede, watch_h, watch_note, poster, poster_alt, film, steps_h, cards, side, cta):
    html = TEMPLATE
    html = re.sub(r"<title>.*?</title>", f"<title>{title} · Genesys Health</title>", html, count=1)
    html = re.sub(r'(<meta name="description" content=")[^"]*', r"\g<1>" + desc, html, count=1)
    for prop in ("og:description", "twitter:description"):
        html = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', r"\g<1>" + desc, html, count=1)
    for prop in ("og:title", "twitter:title"):
        html = re.sub(rf'(<meta (?:property|name)="{prop}" content=")[^"]*', r"\g<1>" + f"{title} · Genesys Health", html, count=1)
    html = html.replace("https://www.genesys-health.com/genesys-patient.html", f"https://www.genesys-health.com/{slug}")
    html = html.replace("https://www.genesys-health.com/assets/img/patient-film-poster.jpg?v=3l2", f"https://www.genesys-health.com/assets/img/{poster}?v=1")
    grid = "".join(card(k, h, p, i % 4) for i, (k, h, p) in enumerate(cards))
    main = f'''<main id="main">
<section class="phead"><div class="wrap"><span class="eyebrow">{eyebrow}</span>
  <h1>{h1}</h1>
  <p>{lede}</p>
</div></section>

<section class="tight film-band"><div class="wrap">
  <div class="sec-head reveal" style="text-align:center;margin-left:auto;margin-right:auto">
    <span class="eyebrow">Watch</span>
    <h2 style="font-size:clamp(24px,3.4vw,38px);margin-top:6px">{watch_h}</h2>
    <p class="muted" style="max-width:60ch;margin:8px auto 0">{watch_note}</p>
  </div>
  <div class="film-stage reveal">
    <button class="film-poster" id="filmPlay" aria-label="Play the film: {title}">
      <img src="assets/img/{poster}?v=1" alt="{poster_alt}" loading="lazy" decoding="async">
      <span class="film-play" aria-hidden="true"><svg viewBox="0 0 24 24" width="30" height="30" fill="currentColor"><path d="M8 5v14l11-7z"/></svg></span>
    </button>
    <video id="filmVideo" class="film-video" controls playsinline preload="none" poster="assets/img/{poster}?v=1">
      <source src="assets/video/{film}-720.mp4?v=1" type="video/mp4" media="(max-width: 767px)">
      <source src="assets/video/{film}.mp4?v=1" type="video/mp4">
      <track kind="captions" src="assets/video/{film}.vtt?v=1" srclang="en" label="English">
    </video>
  </div>
</div></section>

<section class="tight"><div class="wrap">
  <div class="sec-head reveal"><span class="eyebrow">What it does</span><h2>{steps_h}</h2></div>
  <div class="grid-3">{grid}</div>
</div></section>

<section class="tight"><div class="wrap split">
  <div class="reveal"><span class="eyebrow">{side[0][0]}</span>
    <h2 style="font-size:clamp(24px,3.2vw,34px);margin:10px 0 16px">{side[0][1]}</h2>
    <p>{side[0][2]}</p></div>
  <div class="reveal"><span class="eyebrow">{side[1][0]}</span>
    <h2 style="font-size:clamp(24px,3.2vw,34px);margin:10px 0 16px">{side[1][1]}</h2>
    <p>{side[1][2]}</p></div>
</div></section>

<section class="tight"><div class="wrap"><div class="cta reveal"><h2>{cta}</h2>
  <div style="display:flex;gap:11px;flex-wrap:wrap">
    <a class="btn btn-white" href="contact.html">Talk to us <span class="arrow">&rarr;</span></a>
    <a class="btn btn-ghost" href="solutions.html">All solutions</a></div></div></div></section></main>'''
    html = re.sub(r'<main id="main">.*?</main>', lambda m: main, html, count=1, flags=re.S)
    (ROOT / slug).write_text(html, encoding="utf-8")
    print("wrote", slug)

page("genesys-fertility.html", "Genesys Fertility",
     "Genesys for fertility clinics: the couple record, each cycle step by step, signed consents, embryology with witnessed hand-overs, cryostorage, donors and surrogacy, packages and an outcome report in the clinic's own words.",
     "Genesys Fertility &middot; For fertility clinics",
     "Every cycle, <em>on one record.</em>",
     "Fertility care runs across many hands: doctors, nurses, embryologists, the front desk and finance. Genesys keeps it on one couple record, from the first consultation to the antenatal booking, with every step dated, every consent signed and every hand-over in the laboratory witnessed.",
     "Ifeoma and Yakubu, from the first consultation to the antenatal booking.",
     "About 9 minutes. The screens are real, from the Genesys Demonstration Hospital, with demonstration patients. Ifeoma and Yakubu are dramatised.",
     "fertility-film-poster.jpg", "Genesys Fertility film: Ifeoma and Yakubu at home", "genesys-fertility-film",
     "What the clinic records, step by step.",
     [("Couple record", "Partners and children, linked", "The couple record links both partners, and a child born from a cycle sits with the parents who began it. Each link has its own level of access: full, named only, or coded only."),
      ("Cycles", "Each step dated", "Stimulation, monitoring scans with the follicles and lining, the trigger, retrieval, surgical sperm retrieval, insemination for IUI, fertilisation and transfer. A step entered in error is struck out with a reason and stays in view."),
      ("Consents", "No signed consent, no step", "Retrieval, fertilisation, transfer and storage each need the couple&rsquo;s signed consent, with the number of the clinic&rsquo;s own form and the names of who signed. Without it, Genesys refuses the step and says where to record the form."),
      ("Embryology", "A code on every item", "Every egg, sperm sample, dish and straw has its own code, printed as a barcode label. Each hand-over is recorded by one person and changes nothing until a second person confirms it from their own account."),
      ("Grading", "The embryologist&rsquo;s grade", "The Istanbul consensus for day 2 and day 3 embryos, and Gardner for blastocysts, kept with the embryologist&rsquo;s name. Genetic test results are entered as the reporting laboratory wrote them. Genesys works out no grade."),
      ("Cryostorage", "Tanks, positions and renewals", "Each frozen item sits in a named tank by canister and position, under a storage consent with its renewal date. Renewals due lists every consent with something stored under it, soonest first."),
      ("Donors and surrogacy", "Matched by code", "Donors sit on their own register with screening entered as reported, and only a donor a doctor has approved can be matched. The match reaches the couple record as a code; who the donor is shows only to the roles the clinic names, and every look is audited."),
      ("The test and after", "Straight to antenatal care", "A positive pregnancy test opens her antenatal record without registering her again. Her antenatal classes are booked from the same list, and a nurse marks who attended."),
      ("Outcome report", "The clinic&rsquo;s own words", "Cycles close only with one of the clinic&rsquo;s own outcome definitions. The report counts cycles started, the steps they reached and their outcomes, and shows the rate against 3 denominators side by side."),
      ("Packages", "IVF packages, used and left", "Finance sets each package, its price and what it includes. Each use is recorded against it, a medicine it includes is prescribed at nothing and drawn down as dispensed, and a use beyond what is included is refused."),
      ("Theatre", "The clinic&rsquo;s own procedures", "The administrator adds the hospital&rsquo;s own theatre procedures, such as laparoscopy and hysteroscopy, and its own theatres, for booking alongside the standard list."),
      ("Access", "Each role sees its part", "Fertility is switched on hospital by hospital. The doctor, the embryologist, the desk and finance each see what their role allows.")],
     [("For the patient", "Her balance on her phone.", "A patient holding a package sees what is paid, what is still owed and what is left in Genesys Patient, at hospitals that offer it."),
      ("For the clinic", "Built with the clinics that use it.", "Genesys Fertility runs inside the hospital&rsquo;s own Genesys, beside the rest of the patient&rsquo;s record: the front desk, the pharmacy, the bill and the antenatal clinic. Genesys holds no dose, grade or threshold of its own; each comes from the clinic&rsquo;s clinicians.")],
     "Bring Genesys to your fertility clinic.")

page("genesys-aesthetics.html", "Genesys Aesthetics",
     "Genesys for aesthetics and lifestyle medicine: treatment sessions with before and after photos, PRP sample tracking, skin and wellness records, gift vouchers, programmes, exercise plans and an outpatient drip chart.",
     "Genesys Aesthetics &middot; For aesthetics and lifestyle medicine",
     "Her treatments, <em>on one record.</em>",
     "Genesys keeps an aesthetics and lifestyle client&rsquo;s care on one record: her consultation, each treatment session, her photos, her skin and wellness records, her programme, her vouchers and her bills.",
     "Funmilayo, from her first consultation to her 12-week programme.",
     "About 6 and a half minutes. The screens are real, from the Genesys Demonstration Hospital, with a demonstration patient. Funmilayo, her photos and her scenes are dramatised; the clinic scenes are stock footage.",
     "aesthetics-film-poster.jpg", "Genesys Aesthetics film: Funmilayo at her mirror", "genesys-aesthetics-film",
     "What the clinic records, step by step.",
     [("Sessions", "Each treatment, as given", "A doctor or nurse records each session: the treatment, the date and the area, the product and its batch, the settings or units as the clinician writes them, the Fitzpatrick skin type, the consent form and the review date."),
      ("Treatment list", "The clinic&rsquo;s own names", "Each hospital keeps its own treatment list. Once a name is on it, every session is named from it. Genesys holds no dose, setting or interval."),
      ("Photos", "Before and after, side by side", "Photos are filed on the session as before and after, and sit side by side on her record. They are filed as clinical, so only staff with clinical access to her record can open them."),
      ("PRP", "The right tube, every time", "When blood is drawn for PRP, Genesys gives the tube a label. After processing, the sample is used only when the label typed from the tube matches her session; a label from another tube is refused."),
      ("Skin record", "The clinic&rsquo;s own form", "15 measures, from sebum to collagen, each with its colour band and the analyser&rsquo;s figure as printed, then the treatment plan and her morning and evening routines. Genesys gives the colours no meaning."),
      ("Wellness record", "The printout, as printed", "Body composition from the analyser&rsquo;s printout, page by page, each range and flag kept exactly as printed. Her height, weight, blood pressure, pulse, oxygen and temperature go onto the visit as vitals."),
      ("Gift vouchers", "Sold once, used once", "The desk records a voucher after the hospital&rsquo;s own receipting, and Genesys gives it a code for the card. It is used once against a registered client, and finance can cancel one not yet used, with a reason."),
      ("Programmes", "A 12-week programme, tracked", "Finance sets a programme as a course package: its price, how long it is valid and what it includes. Each review and test is recorded against it, and anything beyond what is included is refused."),
      ("Exercise plan", "As the clinician writes it", "The activity, how often, how long and the intensity as written, with a review date, on the same record. Genesys holds no target or limit."),
      ("Drip chart", "Infusions outside the ward", "Once pharmacy has dispensed an intravenous medicine, a nurse starts it on the drip chart with the time and the rate as written, and records the stop and whether there was a reaction. Each step names who did it."),
      ("Branches", "Switched on where it is offered", "Aesthetics and lifestyle medicine is switched on hospital by hospital. Where it is off, none of it shows."),
      ("Access", "Each role sees its part", "The doctor and nurse record sessions, the desk sells vouchers and programmes, and finance sets the prices.")],
     [("For the client", "Her record stays clinical.", "Her photos and treatment records are held like the rest of her medical record, open only to staff with clinical access, and every look at her record is recorded."),
      ("For the clinic", "Built with the clinics that use it.", "Genesys Aesthetics runs inside the hospital&rsquo;s own Genesys, beside the pharmacy, the bill and the rest of the client&rsquo;s record. Treatments, products, prices and programmes are the clinic&rsquo;s own.")],
     "Bring Genesys to your aesthetics clinic.")

# ---------------------------------------------------------------- the Solutions menu and footer on every page
NEW_MEGA = ('<a class="mega-item" href="genesys-fertility.html"><span class="mi-k">Fertility clinics</span><h4>Genesys Fertility</h4><p>Couples, cycles, embryology and storage on one record.</p></a>'
            '<a class="mega-item" href="genesys-aesthetics.html"><span class="mi-k">Aesthetics &amp; lifestyle</span><h4>Genesys Aesthetics</h4><p>Sessions, photos, skin and wellness records, programmes.</p></a>')
PATIENT_MEGA = '<a class="mega-item" href="genesys-patient.html"><span class="mi-k">For patients</span><h4>Genesys Patient</h4><p>The phone app for patients of Genesys hospitals.</p></a>'
NEW_FOOT = '<a href="genesys-fertility.html">Genesys Fertility</a><a href="genesys-aesthetics.html">Genesys Aesthetics</a>'
PATIENT_FOOT = '<a href="genesys-patient.html">Genesys Patient</a>'
changed = 0
for p in sorted(ROOT.glob("*.html")):
    t = p.read_text(encoding="utf-8"); o = t
    if "genesys-fertility.html\"><span class=\"mi-k\"" not in t and PATIENT_MEGA in t:
        t = t.replace(PATIENT_MEGA, PATIENT_MEGA + NEW_MEGA, 1)
        t = t.replace('<div class="mega" id="d3"><div class="mega-grid g3">', '<div class="mega" id="d3"><div class="mega-grid g4">', 1)
    if NEW_FOOT not in t and PATIENT_FOOT + "</div>" in t:
        t = t.replace(PATIENT_FOOT + "</div>", PATIENT_FOOT + NEW_FOOT + "</div>", 1)
    if t != o: p.write_text(t, encoding="utf-8"); changed += 1
print("menus updated in", changed, "pages")

b = (ROOT / "build.py").read_text(encoding="utf-8")
if "genesys-fertility.html" not in b:
    b = b.replace('   ("genesys-patient.html","Genesys Patient","For patients","The phone app for patients of Genesys hospitals."),\n',
                  '   ("genesys-patient.html","Genesys Patient","For patients","The phone app for patients of Genesys hospitals."),\n'
                  '   ("genesys-fertility.html","Genesys Fertility","Fertility clinics","Couples, cycles, embryology and storage on one record."),\n'
                  '   ("genesys-aesthetics.html","Genesys Aesthetics","Aesthetics &amp; lifestyle","Sessions, photos, skin and wellness records, programmes."),\n', 1)
    (ROOT / "build.py").write_text(b, encoding="utf-8"); print("build.py updated")
s = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
if "genesys-fertility.html" not in s:
    s = s.replace("<url><loc>https://www.genesys-health.com/genesys-patient.html</loc></url>",
                  "<url><loc>https://www.genesys-health.com/genesys-patient.html</loc></url>  <url><loc>https://www.genesys-health.com/genesys-fertility.html</loc></url>  <url><loc>https://www.genesys-health.com/genesys-aesthetics.html</loc></url>", 1)
    (ROOT / "sitemap.xml").write_text(s, encoding="utf-8"); print("sitemap updated")
