#!/usr/bin/env python3
"""Adds the Genesys Laboratory, Genesys Pharmacy and Accounting connectors film pages (19 December 2026, at Olamide's word:
"upload all website videos to the website and give them their own page under solutions"), using the page layout from
add_specialty_pages.py, and puts all 3 in the Solutions menu and footer of every page, in build.py and in sitemap.xml.
Safe to run twice."""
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

# PAGES
page("genesys-laboratory.html", "Genesys Laboratory",
     "Genesys for the laboratory: every sample numbered and tracked from the bedside to the bench, each result checked by a second scientist, critical calls logged and quality control charted run by run.",
     "Genesys Laboratory &middot; For laboratories",
     "Every sample, <em>checked at every step.</em>",
     "Genesys follows every sample from the moment it is taken to the moment the result reaches the doctor. Each tube is numbered and labelled when the sample is taken, then tracked to the bench, and each result is checked by a second scientist before the clinician sees it.",
     "A day&rsquo;s work in a Genesys laboratory.",
     "About 12 minutes. The screens are real, from the Genesys Demonstration Hospital, with demonstration patients.",
     "laboratory-film-poster.jpg", "Genesys for the laboratory: from sample to result, checked at every step", "genesys-laboratory-film",
     "What the laboratory records, step by step.",
     [("Collection", "A numbered tube at the bedside", "Choose the tube and the site and press Sample taken. Genesys numbers the tube, ready to label at the bedside."),
      ("Dispatch", "Tracked to the bench", "The tube is dispatched to the laboratory and acknowledged when it arrives, so everyone can see where it is."),
      ("Booking in", "Type the tube number", "When a tube arrives, the scientist types the number on its label to see whose tube it is, and books it in."),
      ("Results", "Single tests, panels and cultures", "A single value, a full blood count entered as a panel, or a urine culture with the microscopy, the organism grown and each sensitivity."),
      ("Vetting", "A second scientist checks", "Each result waits under To vet for somebody else to check it before it goes any further."),
      ("Release", "Straight to the clinician", "Vetting and release can be one step or two. Once a result is released, the clinician who asked for it sees it in their Results."),
      ("Queries", "Results that move too far", "A result that moves too far from the patient&rsquo;s last one is queried. The scientist records what was checked, and the note stays on the result."),
      ("Critical calls", "Every call logged", "When a critical result is released, a call to the clinician is owed. The scientist logs who they spoke to and that the value was read back."),
      ("Quality control", "Charted run by run", "Each control run is charted against the mean. When one fails, Genesys says to hold patient results for that test until the scientist records what was done and a control passes."),
      ("Reports", "Corrections in plain view", "The printed laboratory report shows any correction and who made it.")],
     [("For the clinician", "Results arrive checked.", "A result reaches the doctor only after a second scientist has checked it, and a critical value comes with a logged phone call."),
      ("For the laboratory", "A name on every step.", "Who took the sample, who entered the result, who vetted it and who released it are all on the record.")],
     "Bring Genesys to your laboratory.")

page("genesys-pharmacy.html", "Genesys Pharmacy",
     "Genesys for the pharmacy: prescriptions vetted with allergy, dose and kidney function checks, medicines priced and handed over as stock comes off the shelf, a witnessed controlled drug register, store alerts and batch recalls.",
     "Genesys Pharmacy &middot; For pharmacies",
     "Every prescription, <em>vetted by name.</em>",
     "Prescriptions arrive from the doctor ready to vet, with checks for allergies, doses and kidney function. The pharmacist vets, prices and hands over each medicine, and stock comes off the shelf as it goes. The store flags low and expiring stock, and traces a recalled batch to the shelf it sits on.",
     "A day&rsquo;s work in a Genesys pharmacy.",
     "About 12 minutes. The screens are real, from the Genesys Demonstration Hospital, with demonstration patients.",
     "pharmacy-film-poster.jpg", "Genesys for the pharmacy: from prescription to hand-over, with stock that keeps count", "genesys-pharmacy-film",
     "What the pharmacy records, step by step.",
     [("Vetting", "Allergy and dose checks", "The pharmacist confirms the allergy check once and the dose check on every line. Genesys flags a medicine when the kidney function it depends on has not been measured."),
      ("Pricing", "By the tablet or the pack", "Where a medicine is priced by the tablet, the pharmacist enters how much to give. The price goes on the bill, and the patient pays at the front desk before it is given out."),
      ("Hand-over", "Stock comes off as it goes", "Press Dispense and hand over the medicines. Stock comes off the shelf as each one is handed over."),
      ("Not on the shelf", "Back to the prescriber", "Genesys will not hand over an item that is not on the pharmacy&rsquo;s stock register. The pharmacist queries it back to the prescriber with a note."),
      ("Sales without a prescription", "Still through the pharmacist", "They are entered at the front desk, then priced and vetted by the pharmacist, and handed over as priced."),
      ("Labels", "8 to a sheet", "Medicine labels print for what has been given out, 8 to a sheet, and the sheet can be checked before it prints."),
      ("Controlled drugs", "Every entry witnessed", "An entry in the controlled drug register counts once a second person witnesses it from their own sign-in."),
      ("Store alerts", "What to do, item by item", "Expired stock, items at their reorder level with a suggested amount, batches close to expiry and missing expiry dates, each with what to do next."),
      ("Deliveries", "Batch and expiry recorded", "Each delivery is received into the store with its quantity, batch number, expiry date and manufacturer."),
      ("Recalls", "Traced to the shelf", "Enter the maker and the batch, and Genesys shows where it went. Quarantine it, and its units come off the shelf.")],
     [("For the patient", "Checked before it is handed over.", "Every medicine is vetted under the pharmacist&rsquo;s name before it leaves the pharmacy."),
      ("For the store", "Every batch traced.", "Each batch is traced from delivery to the shelf, so a recalled batch can be found and taken off the shelf.")],
     "Bring Genesys to your pharmacy.")

page("genesys-accounting.html", "Accounting connectors",
     "Genesys V3 sends a hospital&rsquo;s invoices and payments to QuickBooks Online or Zoho Books every 15 minutes, so the finance team does not type each bill in again.",
     "Genesys V3 &middot; QuickBooks Online and Zoho Books",
     "Your bills and payments, <em>in your accounting software.</em>",
     "Many finance teams type each bill twice: once at the front desk, and again in their accounting software. Genesys V3 sends invoices and payments to QuickBooks Online or Zoho Books by itself.",
     "Switching it on, and what arrives on the other side.",
     "About 7 minutes. The screens are real, from the Genesys Demonstration Hospital, with demonstration patients and demonstration accounts in QuickBooks Online and Zoho Books. The 2 short office scenes at the start are AI-generated.",
     "accounting-film-poster.jpg", "Genesys V3 Accounting: your bills and payments, in your accounting software", "genesys-accounting-film",
     "How it works, step by step.",
     [("Connect", "The owner or an administrator", "Only an administrator or the hospital owner can connect accounting software, from Settings. Intuit or Zoho asks once, and the hospital&rsquo;s books are linked."),
      ("Income account", "From your own list", "Nothing is sent until the income account is chosen from the hospital&rsquo;s own list in QuickBooks Online or Zoho Books."),
      ("Sending", "Every 15 minutes", "Once it is switched on, Genesys sends new invoices and payments every 15 minutes. Send now sends them straight away."),
      ("Front desk", "Nothing changes at the desk", "The front desk bills the visit and takes the payment as before. Nobody types these bills anywhere else."),
      ("HMO bills", "Under the payer", "A visit an HMO covers arrives as an invoice under that HMO, dated the day of the visit, waiting for the HMO to pay."),
      ("Self-paying patients", "Under Cash patients", "Patients who pay for themselves go under one customer, Cash patients, with the hospital number in the notes. The desk payment is applied, and the invoice is marked paid."),
      ("What happened", "Each send and its result", "What happened shows each send and what went. Anything that could not be sent shows there with the reason."),
      ("Privacy", "Clinical details stay in Genesys", "The patient&rsquo;s name and anything clinical stay in Genesys."),
      ("Zoho Books", "Books kept in naira", "When Zoho Books connects, Genesys checks that the organisation keeps its books in naira."),
      ("One at a time", "One accounting system at a time", "Genesys connects to one accounting system at a time. Disconnecting stops the sending, and everything already sent stays in your books.")],
     [("For finance", "Bills you no longer type twice.", "Invoices and payments arrive in QuickBooks Online or Zoho Books by themselves, under the right payer."),
      ("For hospitals on Genesys V3", "Switch it on under Settings.", "If your hospital already uses Genesys V3, an administrator or the owner can switch it on today, under Settings.")],
     "Connect Genesys to your accounts.")

# ---------------------------------------------------------------- the Solutions menu and footer on every page
NEW_MEGA = ('<a class="mega-item" href="genesys-laboratory.html"><span class="mi-k">Laboratories</span><h4>Genesys Laboratory</h4><p>Every sample tracked, every result checked twice.</p></a>'
            '<a class="mega-item" href="genesys-pharmacy.html"><span class="mi-k">Pharmacies</span><h4>Genesys Pharmacy</h4><p>Vetting, hand-over, controlled drugs and stock.</p></a>'
            '<a class="mega-item" href="genesys-accounting.html"><span class="mi-k">QuickBooks &middot; Zoho</span><h4>Accounting connectors</h4><p>Bills and payments sent to your accounting software.</p></a>')
AFTER_MEGA = '<h4>Genesys Aesthetics</h4><p>Sessions, photos, skin and wellness records, programmes.</p></a>'
NEW_FOOT = '<a href="genesys-laboratory.html">Genesys Laboratory</a><a href="genesys-pharmacy.html">Genesys Pharmacy</a><a href="genesys-accounting.html">Accounting connectors</a>'
AFTER_FOOT = '<a href="genesys-aesthetics.html">Genesys Aesthetics</a>'
changed = 0
for p in sorted(ROOT.glob("*.html")):
    t = p.read_text(encoding="utf-8"); o = t
    if 'genesys-laboratory.html"><span class="mi-k"' not in t and AFTER_MEGA in t:
        t = t.replace(AFTER_MEGA, AFTER_MEGA + NEW_MEGA, 1)
    if NEW_FOOT not in t and AFTER_FOOT + "</div>" in t:
        t = t.replace(AFTER_FOOT + "</div>", AFTER_FOOT + NEW_FOOT + "</div>", 1)
    if t != o: p.write_text(t, encoding="utf-8"); changed += 1
print("menus updated in", changed, "pages")

b = (ROOT / "build.py").read_text(encoding="utf-8")
if "genesys-laboratory.html" not in b:
    a = '   ("genesys-aesthetics.html","Genesys Aesthetics","Aesthetics &amp; lifestyle","Sessions, photos, skin and wellness records, programmes."),\n'
    b = b.replace(a, a +
        '   ("genesys-laboratory.html","Genesys Laboratory","Laboratories","Every sample tracked, every result checked twice."),\n'
        '   ("genesys-pharmacy.html","Genesys Pharmacy","Pharmacies","Vetting, hand-over, controlled drugs and stock."),\n'
        '   ("genesys-accounting.html","Accounting connectors","QuickBooks &middot; Zoho","Bills and payments sent to your accounting software."),\n', 1)
    (ROOT / "build.py").write_text(b, encoding="utf-8"); print("build.py updated")
s = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
if "genesys-laboratory.html" not in s:
    a = "<url><loc>https://www.genesys-health.com/genesys-aesthetics.html</loc></url>"
    s = s.replace(a, a + "  <url><loc>https://www.genesys-health.com/genesys-laboratory.html</loc></url>  <url><loc>https://www.genesys-health.com/genesys-pharmacy.html</loc></url>  <url><loc>https://www.genesys-health.com/genesys-accounting.html</loc></url>", 1)
    (ROOT / "sitemap.xml").write_text(s, encoding="utf-8"); print("sitemap updated")
