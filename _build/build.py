"""Build the QHC static site: python3 build.py  (writes HTML into ./site)."""
import json, os, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)  # repo root

# ------------------------------------------------------------------ business details
BIZ = "QHC Aircond & Electrical Service Enterprise"
SHORT = "QHC Aircond & Electrical"
SSM = "JR0196399-P"
PHONE_DISPLAY = "+60 11-2119 4462"
PHONE_TEL = "+601121194462"
WA_NUM = "601121194462"
EMAIL = "info@qhcaircond.com"            # PLACEHOLDER: replace with the real email
HOURS = "Mon to Sun, 9:00 AM to 7:00 PM"   # PLACEHOLDER: replace with real hours
HOURS_SCHEMA = "Mo-Su 09:00-19:00"         # keep in step with HOURS
SITE_URL = ""                               # set to e.g. https://www.qhcaircond.com once you have a domain
AREAS = ["Kuala Lumpur", "Selangor", "Petaling Jaya", "Shah Alam", "Subang Jaya", "Klang", "Puchong", "Cheras", "Kajang"]

def wa(text="Hi QHC, I'd like to enquire about your aircond / electrical service."):
    return f"https://wa.me/{WA_NUM}?text=" + urllib.parse.quote(text)

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

# ------------------------------------------------------------------ icons
P = {
 "wa": '<path fill="currentColor" stroke="none" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/>',
 "phone": '<path d="M5 3h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 7.1 7.1l1.4-2.3L21 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "checkc": '<circle cx="12" cy="12" r="9"/><path d="M8 12.3l2.8 2.8L16.2 9.5"/>',
 "star": '<path fill="currentColor" stroke="none" d="M12 2.8l2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.2l-5.6 3 1.1-6.3L2.9 9.5l6.3-.9z"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "left": '<path d="M15 6l-6 6 6 6"/>', "right": '<path d="M9 6l6 6-6 6"/>',
 "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>', "x": '<path d="M6 6l12 12M18 6L6 18"/>',
 "install": '<rect x="2.5" y="4" width="19" height="7" rx="2"/><path d="M5 8.5h14M8 14v6M12 14v4M16 14v6"/>',
 "wash": '<rect x="2.5" y="3.5" width="19" height="7" rx="2"/><path d="M5 7.5h14"/><path d="M8 14.5c0 1.2-1 2-1 3a1 1 0 0 0 2 0c0-1-1-1.8-1-3zM12 13.5c0 1.6-1.4 2.6-1.4 4a1.4 1.4 0 0 0 2.8 0c0-1.4-1.4-2.4-1.4-4zM16 14.5c0 1.2-1 2-1 3a1 1 0 0 0 2 0c0-1-1-1.8-1-3z"/>',
 "repair": '<path d="M14.5 6.5a4 4 0 0 0 5.2 5.2l-8.9 8.9a2.1 2.1 0 0 1-3-3l8.9-8.9a4 4 0 0 1-2.2-2.2z"/><path d="M14.5 6.5L17 4l3 3-2.5 2.5"/>',
 "gas": '<path d="M12 13l4-4"/><path d="M4.5 18a9 9 0 1 1 15 0z"/><circle cx="12" cy="13" r="1.4"/>',
 "bolt": '<path d="M13 2.5L4.5 13.5H11l-1 8 8.5-11H12z"/>',
 "plug": '<path d="M9 2.5v5M15 2.5v5M6.5 7.5h11v4a5.5 5.5 0 0 1-11 0zM12 17v4.5"/>',
 "cal": '<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4M9 14.5l2 2 4-4"/>',
 "building": '<path d="M4 21V5l8-2.5V21M12 8h8v13M2.5 21h19"/><path d="M7 8h2M7 12h2M7 16h2M15 12h2M15 16h2"/>',
 "tech": '<circle cx="12" cy="8" r="4"/><path d="M8 5.5h8M4.5 21a7.5 7.5 0 0 1 15 0"/><path d="M15.5 17l1.5 1.5 3-3"/>',
 "fast": '<circle cx="13" cy="13" r="8"/><path d="M13 9v4l2.5 1.5M2 8h4M1.5 12h3M2 16h4M11 2.5h4"/>',
 "tag": '<path d="M3 12.5V4a1 1 0 0 1 1-1h8.5L21 11.5 12.5 20z"/><circle cx="8" cy="8" r="1.6"/>',
 "gem": '<path d="M6 3.5h12l3.5 5L12 21 2.5 8.5z"/><path d="M2.5 8.5h19M9 3.5 7.5 8.5 12 21l4.5-12.5L15 3.5"/>',
 "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
 "smile": '<circle cx="12" cy="12" r="9"/><path d="M8 14.5a5 5 0 0 0 8 0M9 9.5h.01M15 9.5h.01"/>',
 "shield": '<path d="M12 2.5l8 3v6c0 5-3.5 8.6-8 10-4.5-1.4-8-5-8-10v-6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13.5" width="4" height="6" rx="1.5"/><rect x="17" y="13.5" width="4" height="6" rx="1.5"/><path d="M19 19.5a3 3 0 0 1-3 2.5h-3"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
 "quote": '<path d="M6 3.5h9l4 4V20.5H6z"/><path d="M14.5 3.5v4.5H19M9 12h7M9 15.5h7"/>',
 "van": '<path d="M2.5 6.5h11v10h-11zM13.5 9.5h4l3.5 3.5v3.5h-7.5z"/><circle cx="6.5" cy="17.5" r="2"/><circle cx="17" cy="17.5" r="2"/>',
 "thumb": '<path d="M7.5 21h-4V10h4zM7.5 10l4-7.5a2.3 2.3 0 0 1 2.5 2.7L13.2 9H19a2 2 0 0 1 2 2.3l-1.3 7.6A2.5 2.5 0 0 1 17.2 21H7.5"/>',
 "id": '<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><circle cx="9" cy="11" r="2.3"/><path d="M5.8 16.5a3.4 3.4 0 0 1 6.4 0M14.5 9.5h4M14.5 13h4"/>',
 "warn": '<path d="M12 3l10 17.5H2z"/><path d="M12 10v4.5M12 17.5h.01"/>',
 "drop": '<path d="M12 3s6.5 7 6.5 11.5a6.5 6.5 0 0 1-13 0C5.5 10 12 3 12 3z"/>',
 "temp": '<path d="M10 14.5V5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z"/><path d="M12 9v7"/>',
 "noise": '<path d="M4 9.5h3.5L12 5v14l-4.5-4.5H4z"/><path d="M16 9a4.5 4.5 0 0 1 0 6M18.5 6.5a8 8 0 0 1 0 11"/>',
 "smell": '<path d="M7 20c-2-3 2-5 0-8s2-5 0-8M12 20c-2-3 2-5 0-8s2-5 0-8M17 20c-2-3 2-5 0-8s2-5 0-8"/>',
 "money": '<rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.8"/><path d="M6 9.5v5M18 9.5v5"/>',
 "power": '<path d="M12 3v8M7 6a7.5 7.5 0 1 0 10 0"/>',
 "light": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
 "fan": '<circle cx="12" cy="12" r="2"/><path d="M12 10c0-4 1-7 4-7s2.5 4-2 7M14 12c4 0 7 1 7 4s-4 2.5-7-2M12 14c0 4-1 7-4 7s-2.5-4 2-7M10 12c-4 0-7-1-7-4s4-2.5 7 2"/>',
 "heater": '<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M12 7v6M9.5 17h5"/>',
}

def ic(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')

LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#1EA7E1"/><stop offset="1" stop-color="#0B2A4A"/></linearGradient></defs>'
        '<rect width="48" height="48" rx="13" fill="url(#lg)"/>'
        '<g stroke="#fff" stroke-width="2.6" stroke-linecap="round" fill="none"><path d="M20 9v24M9.6 15l20.8 12M9.6 27l20.8-12"/>'
        '<path d="M16.5 10.5L20 13l3.5-2.5M16.5 31.5L20 29l3.5 2.5"/></g>'
        '<path d="M34 22l-8 12h5.5l-2 9 9.5-13H33l2.5-8z" fill="#FFB400" stroke="#0B2A4A" stroke-width="1.6" stroke-linejoin="round"/></svg>')

GOOGLE = ('<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.1H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.6-.4-3.9z"/>'
          '<path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/>'
          '<path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/>'
          '<path fill="#1976D2" d="M43.6 20.1H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.6-.4-3.9z"/></svg>')

# ------------------------------------------------------------------ content
SERVICES = [  # key, icon, title, text, kind, tag, page anchor
 ("install", "install", "Aircond Installation", "New wall-mounted, cassette and ceiling units installed with neat piping, proper brackets and a full test run before we leave.", "ac", "", "aircond-services.html#installation"),
 ("wash", "wash", "Aircond Chemical Wash", "Full dismantle and chemical cleaning of the coil, blower and drain tray. Colder air, lower bills and no more bad smell.", "ac", "Most booked", "aircond-services.html#chemical-wash"),
 ("repair", "repair", "Aircond Repair", "Not cold, leaking water, noisy or not switching on? We trace the fault and fix it on the spot wherever possible.", "ac", "", "aircond-services.html#repair"),
 ("gas", "gas", "Gas Top Up", "Pressure check, leak inspection and refrigerant top up for R32, R410A and R22 units to bring back full cooling.", "ac", "", "aircond-services.html#gas-top-up"),
 ("einstall", "bolt", "Electrical Installation", "Wiring, power points, lighting, ceiling fans, water heaters and dedicated power lines for new aircond units.", "el", "", "electrical-services.html#installation"),
 ("erepair", "plug", "Electrical Repair", "Tripping DB, short circuits, no power, faulty switches and sockets. Safe, tidy troubleshooting and repair.", "el", "", "electrical-services.html#repair"),
 ("maint", "cal", "Maintenance", "Scheduled general servicing for homes and offices so every unit runs efficiently and lasts longer.", "ac", "", "aircond-services.html#maintenance"),
 ("comm", "building", "Commercial Services", "Offices, shops, restaurants and condo management. Multi-unit servicing, cassette and ducted systems.", "ac", "", "aircond-services.html#commercial"),
]

WHY = [
 ("tech", "Professional Technicians", "Trained, experienced technicians who explain the problem before they fix it."),
 ("fast", "Fast Response", "Quick replies on WhatsApp and same-day slots across KL and Selangor when available."),
 ("tag", "Affordable Pricing", "Clear quotations up front. You approve the price before any work begins."),
 ("gem", "High Quality Materials", "Proper copper piping, insulation, brackets and branded electrical parts."),
 ("spark", "Clean Workmanship", "Floors covered, tidy piping and trunking, and we clean up when we finish."),
 ("smile", "Customer Satisfaction", "500+ happy customers across the Klang Valley and counting."),
 ("shield", "Warranty Available", "Workmanship warranty on installation and repair jobs for peace of mind."),
 ("headset", "Friendly Support", "Real people on WhatsApp and phone, before and after the job."),
]

STEPS = [
 ("chat", "Contact Us", "WhatsApp or call with your unit type, problem and location. Photos help."),
 ("quote", "Receive Free Quotation", "We reply with a clear price and the earliest available slot."),
 ("van", "Technician Visits", "Our technician arrives on time, fully equipped, and protects your home."),
 ("thumb", "Problem Solved", "Work is tested in front of you. Cool air, safe power, happy customer."),
]

FAQ_HOME = [
 ("How much is chemical wash?", "It depends on the unit type and horsepower. As a guide, chemical wash for a standard wall-mounted 1.0 to 1.5HP unit in the Klang Valley usually costs about RM120 to RM180, with better rates for multiple units. Send us your unit brand, HP and quantity on WhatsApp for an exact quote."),
 ("How long does installation take?", "A standard wall-mounted unit usually takes 2 to 4 hours, including bracket, piping, drainage, wiring and a test run. Longer piping runs, wall hacking or multiple units take longer, and we will tell you the expected time before we start."),
 ("Do you provide warranty?", "Yes. Warranty is available on our installation and repair work, and new units also carry the manufacturer's warranty. Your quotation states exactly what is covered and for how long."),
 ("Do you provide same day service?", "Yes, same-day service is available in most parts of Kuala Lumpur and Selangor, subject to technician availability. WhatsApp us early in the day for the best chance of a same-day slot."),
 ("Which brands do you support?", "We service and install all major brands, including Daikin, Panasonic, Mitsubishi Electric, York, Midea, Acson, Gree, LG, Samsung and Sharp, for both residential and commercial units."),
]
FAQ_MORE = {
 "Aircond service": [
  ("What is the difference between general service and chemical wash?", "General service cleans the filters, front panel and drain, and checks the unit while it stays on the wall. Chemical wash goes further: we dismantle the unit and chemically clean the coil, blower wheel and drain tray to remove built-up dirt and mould. Choose chemical wash if the air is weak, smelly or the unit has not been cleaned for a long time."),
  ("How often should I service my aircond?", "For homes, a general service every 3 to 6 months and a chemical wash every 6 to 12 months keeps most units running well. Units used all day, or in dusty or kitchen areas, need more frequent cleaning."),
  ("Why is my aircond leaking water?", "The most common cause is a blocked drain pipe or a dirty drain tray. A low refrigerant level, a poorly sloped unit or a cracked tray can also cause leaks. Switch the unit off and WhatsApp us a photo; most leaks are fixed in a single visit."),
  ("Why is my aircond not cold?", "Usually a dirty coil, clogged filter or low gas. We check pressure, airflow and electrical parts, then recommend a wash, gas top up or repair and tell you the price first."),
 ],
 "Electrical": [
  ("My house keeps tripping. Can you fix it?", "Yes. Tripping is often caused by a faulty appliance, a water leak into wiring, an overloaded circuit or a worn RCCB. We test each circuit, find the cause and fix it safely."),
  ("Can you install a new power point for my aircond?", "Yes. New aircond units should have a dedicated power line with the correct cable size and breaker. We can do the wiring and installation together in one visit."),
 ],
 "Booking & service": [
  ("Do you serve commercial properties?", "Yes. We work with offices, shops, restaurants, clinics and condominium management, including multi-unit servicing and maintenance schedules."),
  ("How do I get a quotation?", "The fastest way is WhatsApp. Send your location, unit type and horsepower, quantity and a short description or photo of the problem, and we will reply with a free quotation."),
  ("Which areas do you cover?", "We cover Kuala Lumpur and Selangor, including Petaling Jaya, Shah Alam, Subang Jaya, Klang, Puchong, Cheras and Kajang. Ask us on WhatsApp if your area is not listed."),
 ],
}

REVIEWS = [  # placeholder reviews: replace with real Google reviews
 ("A", "#1EA7E1", "Professional service."),
 ("B", "#0B2A4A", "Very friendly technician."),
 ("C", "#E58A00", "Highly recommended."),
]

GALLERY = [  # file, title, caption, category
 ("after-wash.svg", "Chemical wash result", "Coil cleaned, airflow restored", "wash"),
 ("before-wash.svg", "Before chemical wash", "Dirt and mould on the coil", "wash"),
 ("installation.svg", "Wall-mounted installation", "Neat trunking and outdoor unit", "install"),
 ("outdoor.svg", "Outdoor units", "Condensers on a rooftop bracket", "install"),
 ("electrical.svg", "DB board upgrade", "New breakers and RCCB", "electrical"),
 ("lighting.svg", "Lighting installation", "Ceiling lights and switches", "electrical"),
 ("completed.svg", "Living room unit", "Completed residential job", "done"),
 ("commercial.svg", "Office cassette units", "Completed commercial job", "done"),
]

NAV = [("index.html", "Home"), ("about.html", "About Us"), ("aircond-services.html", "Aircond Services"),
       ("electrical-services.html", "Electrical Services"), ("gallery.html", "Gallery"), ("reviews.html", "Reviews"),
       ("faq.html", "FAQ"), ("contact.html", "Contact")]

# ------------------------------------------------------------------ schema
def business_schema():
    d = {
        "@context": "https://schema.org",
        "@type": ["HVACBusiness", "Electrician"],
        "name": BIZ,
        "telephone": PHONE_TEL,
        "email": EMAIL,
        "image": "assets/img/og-image.svg",
        "priceRange": "RM",
        "identifier": {"@type": "PropertyValue", "name": "SSM", "value": SSM},
        "address": {"@type": "PostalAddress", "addressRegion": "Kuala Lumpur", "addressCountry": "MY"},
        "areaServed": [{"@type": "City", "name": a} for a in AREAS],
        "openingHours": HOURS_SCHEMA,
        "sameAs": [f"https://wa.me/{WA_NUM}"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Aircond & Electrical Services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[2]}} for s in SERVICES]},
    }
    if SITE_URL:
        d["url"] = SITE_URL
    return d

def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

# ------------------------------------------------------------------ layout
def head(title, desc, page, schemas):
    canon = f'<link rel="canonical" href="{SITE_URL}/{"" if page == "index.html" else page}">' if SITE_URL else ""
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    return f"""<!doctype html>
<html lang="en-MY">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="claude:viewport-fit-sides" content="cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0B2A4A">
{canon}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(BIZ)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="assets/img/og-image.svg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="loader" aria-hidden="true"><div class="loader-in">
<svg viewBox="0 0 72 72"><circle cx="36" cy="36" r="34" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="2"/><g class="fan" fill="#1EA7E1"><path d="M36 32c-2-10 0-20 8-22 6 2 2 12-8 22zM40 36c10-2 20 0 22 8-2 6-12 2-22-8zM36 40c2 10 0 20-8 22-6-2-2-12 8-22zM32 36c-10 2-20 0-22-8 2-6 12-2 22 8z"/><circle cx="36" cy="36" r="4" fill="#FFB400"/></g></svg>
<span>QHC Aircond &amp; Electrical</span><div class="loader-bar"><i></i></div></div></div>
"""

def header(page):
    cur = ' aria-current="page"'
    items = "".join(f'<li><a href="{h}"{cur if h == page else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<header class="nav">
<div class="nav-in">
<a class="brand" href="index.html" aria-label="QHC Aircond and Electrical, home">{LOGO}<span><b>QHC</b><small>Aircond &amp; Electrical Service</small></span></a>
<nav aria-label="Main"><ul class="links">{items}</ul></nav>
<a class="btn btn-wa nav-cta" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}WhatsApp</a>
<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">{ic("menu")}</button>
</div>
</header>
<div class="drawer" id="drawer"><ul>{items}</ul>
<div class="btns"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}WhatsApp Now</a><a class="btn btn-glass" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div>
"""

def cta_band(title="Need your aircond or wiring fixed this week?", sub="Send us a WhatsApp with your location and problem. Free quotation, fast reply."):
    return f"""<section class="band cta"><div class="wrap cta-in rv">
<div><h2>{title}</h2><p>{sub}</p></div>
<div class="btns"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}WhatsApp Now</a><a class="btn btn-amber" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a></div>
</div></section>"""

def footer():
    svc = "".join(f'<li><a href="{s[6]}">{s[2]}</a></li>' for s in SERVICES[:6])
    pages = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f"""<footer class="foot">
<div class="wrap foot-grid">
<div><a class="brand" href="index.html">{LOGO}<span><b>QHC</b><small>Aircond &amp; Electrical Service</small></span></a>
<p>Professional aircond and electrical services for homes and businesses across Kuala Lumpur and Selangor.</p>
<p style="margin-top:12px">{BIZ}<br>SSM: {SSM}</p></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Pages</h4><ul>{pages}</ul></div>
<div><h4>Get in touch</h4><ul class="foot-c">
<li>{ic("wa")}<a href="{wa()}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a></li>
<li>{ic("phone")}<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
<li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>{ic("clock")}<span>{HOURS}</span></li>
<li>{ic("pin")}<span>Kuala Lumpur &amp; Selangor</span></li>
</ul></div>
</div>
<div class="wrap foot-bot"><span>&copy; <span data-year>2026</span> {BIZ}. All rights reserved.</span><span>Aircond installation, chemical wash, repair, gas top up and electrical services in KL &amp; Selangor.</span></div>
</footer>
<div class="fab">
<button class="f-top" aria-label="Back to top">{ic("up")}</button>
<a class="f-call" href="tel:{PHONE_TEL}" aria-label="Call now">{ic("phone")}<span class="tip">Call now</span></a>
<a class="f-wa" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ic("wa")}<span class="tip">Chat on WhatsApp</span></a>
</div>
<div class="mbar"><a class="btn btn-glass" href="tel:{PHONE_TEL}">{ic("phone")}Call</a><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}WhatsApp Now</a></div>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""

def page_hero(title, sub, crumb, img="hero.svg"):
    return f"""<section class="phero">
<div class="hero-bg"><img src="assets/img/{img}" alt="" fetchpriority="high"></div>
<div class="phero-in">
<ol class="crumbs"><li><a href="index.html">Home</a></li><li aria-current="page">{crumb}</li></ol>
<h1>{title}</h1><p>{sub}</p>
<div class="btns"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}WhatsApp Now</a><a class="btn btn-glass" href="contact.html#quote">Get Free Quote</a></div>
</div></section>"""

# ------------------------------------------------------------------ sections
def sec_services(full_link=True):
    cards = ""
    for i, (k, icon, t, d, kind, tag, href) in enumerate(SERVICES):
        tg = f'<span class="tag">{tag}</span>' if tag else ""
        cards += f"""<article class="svc{' el' if kind == 'el' else ''} rv d{i % 4}">{tg}
<div class="ic">{ic(icon)}</div><h3>{t}</h3><p>{d}</p>
<a class="more" href="{wa(f'Hi QHC, I would like a quote for {t}.')}" target="_blank" rel="noopener">Get a quote {ic("arrow")}</a></article>"""
    return f"""<section class="band" id="services"><div class="wrap">
<div class="head center rv"><span class="kicker">{ic("fan")} Our services</span><h2>Everything your aircond and wiring need, done properly</h2>
<p>One trusted team for installation, cleaning, repair and electrical work, for homes, offices and shops.</p></div>
<div class="grid g4">{cards}</div>
<div class="center-cta rv"><a class="btn btn-navy" href="aircond-services.html">Aircond services</a><a class="btn btn-line" href="electrical-services.html">Electrical services</a></div>
</div></section>"""

def sec_why():
    cards = "".join(f'<div class="glass why-card rv d{i % 4}"><div class="ic">{ic(icn)}</div><h3>{t}</h3><p>{d}</p></div>' for i, (icn, t, d) in enumerate(WHY))
    return f"""<section class="band dark why"><div class="wrap">
<div class="head center rv"><span class="kicker">{ic("shield")} Why choose QHC</span><h2>The standard you expect from a bigger company, with a local team's care</h2></div>
<div class="grid g4">{cards}</div></div></section>"""

def ba_slider():
    return f"""<div class="ba rv">
<img class="before" src="assets/img/before-wash.svg" alt="Aircond coil before chemical wash, covered in dirt and mould" loading="lazy">
<img class="after" src="assets/img/after-wash.svg" alt="The same aircond coil after chemical wash, clean and bright" loading="lazy">
<span class="sample">Sample image</span>
<span class="lbl l">Before</span><span class="lbl r">After</span><span class="handle"></span>
<input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after chemical wash">
</div>"""

def sec_gallery():
    items = "".join(f"""<figure class="car-item"><span class="sample">Sample</span><img src="assets/img/{f}" alt="{t}" loading="lazy"><figcaption><b>{t}</b><small>{c}</small></figcaption></figure>"""
                    for f, t, c, _ in GALLERY if f != "before-wash.svg")
    return f"""<section class="band soft" id="gallery"><div class="wrap">
<div class="head rv"><span class="kicker">{ic("spark")} Before &amp; after</span><h2>See the difference a proper chemical wash makes</h2></div>
<div class="gal">{ba_slider()}
<div class="gal-side rv d1"><h3>Real results, not promises</h3><p>Drag the slider to compare. Below are installation, electrical and completed projects from across KL and Selangor.</p>
<div class="car"><div class="car-track" aria-label="Project photos">{items}</div>
<div class="car-nav" style="margin-top:14px"><button data-prev aria-label="Previous photo">{ic("left")}</button><button data-next aria-label="Next photo">{ic("right")}</button><a href="gallery.html">View full gallery →</a></div></div>
</div></div></div></section>"""

# map coordinates: lng 101.38-101.86 -> x 20-480, lat 3.22-2.94 -> y 20-380
PINS = {
 "Kuala Lumpur": (3.139, 101.687, 12, -14, "start"),
 "Petaling Jaya": (3.107, 101.606, -12, -12, "end"),
 "Shah Alam": (3.073, 101.518, 0, -16, "middle"),
 "Subang Jaya": (3.050, 101.585, -12, 18, "end"),
 "Klang": (3.044, 101.445, 0, 26, "middle"),
 "Puchong": (3.025, 101.617, 12, 18, "start"),
 "Cheras": (3.090, 101.750, 12, 4, "start"),
 "Kajang": (2.993, 101.787, -12, 22, "end"),
}

def map_svg():
    def xy(lat, lng):
        return round(20 + (lng - 101.38) / 0.48 * 460), round(20 + (3.22 - lat) / 0.28 * 360)
    pts = {k: xy(v[0], v[1]) for k, v in PINS.items()}
    s = '<svg viewBox="0 0 500 400" role="group" aria-label="Map of QHC service areas in Kuala Lumpur and Selangor">'
    for gx in range(0, 500, 40):
        s += f'<line x1="{gx}" y1="0" x2="{gx}" y2="400" stroke="#fff" stroke-opacity=".04"/>'
    for gy in range(0, 400, 40):
        s += f'<line x1="0" y1="{gy}" x2="500" y2="{gy}" stroke="#fff" stroke-opacity=".04"/>'
    s += ('<g class="pin" data-pin="Selangor" tabindex="0" role="button" aria-label="Selangor">'
          '<path class="st" d="M30 120 C 60 40, 200 10, 330 30 C 430 45, 490 120, 480 220 C 470 320, 420 390, 300 385 C 200 380, 120 360, 60 300 C 20 260, 10 180, 30 120 Z"/>'
          '<text x="62" y="70" style="font-size:14px;letter-spacing:.06em">SELANGOR</text></g>')
    s += '<path d="M282 86 C 320 70, 360 84, 362 116 C 364 150, 340 172, 310 170 C 280 168, 262 150, 264 122 C 266 104, 270 92, 282 86 Z" fill="rgba(30,167,225,.12)" stroke="rgba(99,200,242,.5)" stroke-width="1.5"/>'
    roads = [("Klang", "Shah Alam"), ("Shah Alam", "Petaling Jaya"), ("Petaling Jaya", "Kuala Lumpur"), ("Kuala Lumpur", "Cheras"),
             ("Cheras", "Kajang"), ("Subang Jaya", "Puchong"), ("Shah Alam", "Subang Jaya"), ("Subang Jaya", "Petaling Jaya"), ("Puchong", "Kajang")]
    for a, b in roads:
        (x1, y1), (x2, y2) = pts[a], pts[b]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 10
        s += f'<path d="M{x1} {y1} Q{mx:.0f} {my:.0f} {x2} {y2}" fill="none" stroke="#63C8F2" stroke-opacity=".35" stroke-width="2" stroke-dasharray="5 6"/>'
    for name, (lat, lng, dx, dy, anchor) in PINS.items():
        x, y = pts[name]
        s += (f'<g class="pin{" on" if name == "Kuala Lumpur" else ""}" data-pin="{name}" tabindex="0" role="button" aria-label="{name}">'
              f'<circle class="halo" cx="{x}" cy="{y}" r="14"/><circle class="core" cx="{x}" cy="{y}" r="7"/>'
              f'<text x="{x+dx}" y="{y+dy}" text-anchor="{anchor}">{name}</text></g>')
    return s + "</svg>"

def sec_areas():
    chips = "".join(f'<button class="chip" data-area="{a}" aria-pressed="{"true" if a == "Kuala Lumpur" else "false"}">{ic("pin")}{a}</button>' for a in AREAS)
    return f"""<section class="band" id="areas"><div class="wrap areas">
<div class="map rv">{map_svg()}<div class="map-legend"><span>Tap a town to check coverage</span><span>Klang Valley</span></div></div>
<div class="rv d1"><div class="head" style="margin-bottom:0"><span class="kicker">{ic("pin")} Service areas</span><h2>Serving homes and businesses across KL &amp; Selangor</h2>
<p>Our technicians cover the whole Klang Valley every day. Pick your area to book a visit.</p></div>
<div class="chips">{chips}</div>
<div class="area-note"><p data-area-text>Yes, we serve Kuala Lumpur. Same-day slots when available.</p>
<a class="btn btn-wa" data-area-link href="{wa('Hi QHC, I need aircond/electrical service in Kuala Lumpur. Is there a slot available?')}" target="_blank" rel="noopener">{ic("wa")}Book this area</a></div>
</div></div></section>"""

def review_cards():
    out = ""
    for i, (ini, col, text) in enumerate(REVIEWS):
        out += f"""<article class="review rv d{i}"><div class="rv-who"><span class="rv-av" style="background:{col}">{ini}</span>
<div><b>Customer name</b><small>Google review</small></div><span class="g">{GOOGLE}</span></div>
<div class="rv-stars" aria-label="5 out of 5 stars">★★★★★</div><p>{text}</p><span class="ph">Placeholder: replace with a real Google review</span></article>"""
    return out

def sec_reviews():
    return f"""<section class="band soft" id="reviews"><div class="wrap">
<div class="rv-top"><div class="head rv"><span class="kicker">{ic("star")} Customer reviews</span><h2>What our customers say</h2><p>Trusted by 500+ happy customers across Kuala Lumpur and Selangor.</p></div>
<div class="gbadge rv d1">{GOOGLE}<div><b>★★★★★ Google Reviews</b><small>Read and leave reviews on Google</small></div></div></div>
<div class="grid g3">{review_cards()}</div>
<div class="center-cta rv"><a class="btn btn-navy" href="reviews.html">See all reviews</a></div>
</div></section>"""

def sec_process(soft=False):
    steps = "".join(f'<div class="step rv d{i}"><div class="num">{ic(icn)}<i>{i+1}</i></div><small>Step {i+1}</small><h3>{t}</h3><p>{d}</p></div>' for i, (icn, t, d) in enumerate(STEPS))
    return f"""<section class="band{' soft' if soft else ''}" id="process"><div class="wrap">
<div class="head center rv"><span class="kicker">{ic("check")} How it works</span><h2>From message to cool air in four simple steps</h2></div>
<div class="steps">{steps}</div>
<div class="center-cta rv"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}Start with step 1</a></div>
</div></section>"""

def acc(items, open_first=True):
    return "".join(f'<details{" open" if (i == 0 and open_first) else ""}><summary>{q}<i></i></summary><div class="ans"><p>{a}</p></div></details>' for i, (q, a) in enumerate(items))

def sec_faq():
    return f"""<section class="band" id="faq"><div class="wrap faq-wrap">
<div class="faq-aside rv"><div class="head"><span class="kicker">{ic("chat")} FAQ</span><h2>Questions we hear every day</h2><p>Can't find your answer? Our team replies fast on WhatsApp.</p></div>
<div class="help"><b>Still have a question?</b><p>Send a photo of your unit or DB board and we'll tell you what it needs.</p><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}Ask on WhatsApp</a></div></div>
<div class="acc rv d1">{acc(FAQ_HOME)}<p style="margin-top:8px"><a href="faq.html" style="color:var(--sky);font-weight:700;text-decoration:none">See all FAQs →</a></p></div>
</div></section>"""

def contact_cards():
    return f"""<div class="cinfo">
<a class="ccard" href="tel:{PHONE_TEL}"><span class="ic">{ic("phone")}</span><span><small>Phone</small><b>{PHONE_DISPLAY}</b><span>Tap to call</span></span></a>
<a class="ccard wa" href="{wa()}" target="_blank" rel="noopener"><span class="ic">{ic("wa")}</span><span><small>WhatsApp</small><b>{PHONE_DISPLAY}</b><span>Fastest reply</span></span></a>
<a class="ccard" href="mailto:{EMAIL}"><span class="ic">{ic("mail")}</span><span><small>Email</small><b>{EMAIL}</b></span></a>
<div class="ccard"><span class="ic">{ic("clock")}</span><span><small>Business hours</small><b>{HOURS}</b></span></div>
<div class="ccard wide"><span class="ic">{ic("pin")}</span><span><small>Service areas</small><b>Kuala Lumpur &amp; Selangor</b><span>{", ".join(AREAS[2:])}</span></span></div>
<div class="ccard wide"><span class="ic">{ic("id")}</span><span><small>Registered business</small><b>{BIZ}</b><span>SSM: {SSM}</span></span></div>
</div>"""

def quote_form():
    opts = "".join(f"<option>{s[2]}</option>" for s in SERVICES) + "<option>Other</option>"
    areas = "".join(f"<option>{a}</option>" for a in AREAS) + "<option>Other area</option>"
    return f"""<form class="form" data-wa id="quote" novalidate>
<h3>Get a free quote</h3><p>Fill this in and it opens WhatsApp with your details ready to send.</p>
<div class="frow"><div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required placeholder="Your name"></div>
<div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required placeholder="012-345 6789"></div></div>
<div class="frow"><div class="field"><label for="f-service">Service</label><select id="f-service" name="service">{opts}</select></div>
<div class="field"><label for="f-area">Area</label><select id="f-area" name="area">{areas}</select></div></div>
<div class="field"><label for="f-msg">Details</label><textarea id="f-msg" name="message" placeholder="e.g. 2 units, 1.5HP Daikin, not cold and leaking water"></textarea></div>
<button class="btn btn-wa" type="submit">{ic("wa")}Send via WhatsApp</button>
<div class="form-ok" role="status"><b>Your WhatsApp message is ready.</b><span>If WhatsApp didn't open, <a href="#" target="_blank" rel="noopener">tap here to send it</a>.</span></div>
<p class="fine">We only use your details to reply to your enquiry.</p>
</form>"""

def mapbox():
    return """<div class="mapbox rv"><div class="fallback"><b>Serving Kuala Lumpur &amp; Selangor</b><span>Map loads here on the live site.</span></div>
<iframe title="QHC service area map, Kuala Lumpur and Selangor" src="https://maps.google.com/maps?q=Kuala%20Lumpur%2C%20Malaysia&amp;z=10&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>"""

def sec_contact():
    return f"""<section class="band soft" id="contact"><div class="wrap">
<div class="head rv"><span class="kicker">{ic("phone")} Contact us</span><h2>Talk to a technician today</h2><p>WhatsApp is the fastest way to reach us. Send your location and a photo for a quick quote.</p></div>
<div class="contact"><div class="rv">{contact_cards()}</div><div class="rv d1">{quote_form()}</div></div>
{mapbox()}
</div></section>"""

# ------------------------------------------------------------------ pages
def home():
    hero = f"""<section class="hero">
<div class="hero-bg"><img src="assets/img/hero.svg" alt="QHC technician servicing a wall-mounted air conditioner" fetchpriority="high"></div>
<div class="hero-in"><div class="hero-copy">
<span class="pill"><span class="dot"></span>Same-day service across KL &amp; Selangor</span>
<h1>Professional Aircond &amp; Electrical Services in <em>Kuala Lumpur &amp; Selangor</em></h1>
<div class="sub"><strong>Installation • Chemical Wash • Repair • Electrical Services</strong><span>Fast Response • Professional Technicians • Residential &amp; Commercial</span></div>
<div class="btns"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}WhatsApp Now</a><a class="btn btn-amber" href="contact.html#quote">Get Free Quote {ic("arrow")}</a></div>
<div class="hero-proof"><div class="avatars"><span style="background:#63C8F2">A</span><span style="background:#FFB400">S</span><span style="background:#fff">K</span><span style="background:#9FE3B5">M</span></div>
<span><span class="stars">★★★★★</span><br>Trusted by 500+ happy customers</span></div>
</div></div>
<div class="hero-card"><b>Aircond not cold?</b><p>Send us a photo of your unit and your area. We reply with a price and the earliest slot.</p><a href="{wa('Hi QHC, my aircond is not cold. Can you check it?')}" target="_blank" rel="noopener">Get help on WhatsApp →</a></div>
</section>
<section class="trust" aria-label="Why customers trust QHC"><div class="trust-in rv">
<div class="trust-item big"><span class="ic">{ic("star")}</span><div><b><span class="star">★</span><span data-count="500">500</span>+</b><small>Happy customers</small></div></div>
<div class="trust-item"><span class="ic">{ic("tech")}</span><div><b>Professional Team</b><small>Trained technicians</small></div></div>
<div class="trust-item"><span class="ic">{ic("fast")}</span><div><b>Same Day Service</b><small>When slots allow</small></div></div>
<div class="trust-item"><span class="ic">{ic("building")}</span><div><b>Residential &amp; Commercial</b><small>Homes to offices</small></div></div>
<div class="trust-item"><span class="ic">{ic("shield")}</span><div><b>Quality Guaranteed</b><small>Warranty available</small></div></div>
</div></section>"""
    body = hero + sec_services() + sec_why() + sec_gallery() + sec_areas() + sec_reviews() + sec_process() + sec_faq() + sec_contact() + cta_band()
    return ("index.html", "QHC Aircond & Electrical | Aircond Service KL & Selangor",
            "Aircond installation, chemical wash, repair, gas top up and electrical services in Kuala Lumpur & Selangor. Same-day service. WhatsApp +60 11-2119 4462 for a free quote.",
            body, [business_schema(), faq_schema(FAQ_HOME)])

def about():
    facts = f"""<div class="facts">
<div class="fact glass"><b><span data-count="500">500</span><sup>+</sup></b><span>Happy customers</span></div>
<div class="fact glass"><b><span data-count="9">9</span></b><span>Areas covered daily</span></div>
<div class="fact glass"><b><span data-count="8">8</span></b><span>Core services</span></div>
<div class="fact glass"><b>2<sup>in</sup>1</b><span>Aircond + electrical, one team</span></div></div>"""
    values = "".join(f'<li>{ic("checkc")}<span><b>{t}.</b> {d}</span></li>' for _, t, d in WHY[:6])
    body = page_hero("A local team built to deliver big-company standards", "QHC Aircond &amp; Electrical Service Enterprise keeps homes and businesses across Kuala Lumpur and Selangor cool, powered and safe.", "About Us")
    body += f"""<section class="band"><div class="wrap split">
<div class="media rv"><span class="sample">Sample image</span><img src="assets/img/completed.svg" alt="A completed residential aircond installation by QHC" loading="lazy"></div>
<div class="prose rv d1"><span class="kicker">{ic("id")} Who we are</span><h2>Aircond and electrical specialists, under one roof</h2>
<p>{BIZ} (SSM {SSM}) is a Malaysian service company focused on two things that matter in our climate: air conditioning that keeps you comfortable and electrical systems you can rely on.</p>
<p>Because we handle both, we can install a new unit and run its dedicated power line in the same visit, or trace whether a fault is in the aircond or the wiring without calling a second contractor.</p>
<ul class="ticks">{values}</ul></div></div></section>
<section class="band dark why"><div class="wrap"><div class="head rv"><span class="kicker">{ic("star")} QHC in numbers</span><h2>Growing through word of mouth</h2></div><div class="rv">{facts}</div></div></section>
<section class="band"><div class="wrap split rev">
<div class="media rv"><span class="sample">Sample image</span><img src="assets/img/commercial.svg" alt="Commercial cassette aircond units in an office" loading="lazy"></div>
<div class="prose rv d1"><span class="kicker">{ic("building")} Who we serve</span><h2>Residential and commercial clients</h2>
<p>From a single bedroom unit in a condo to multiple cassette units in an office or restaurant, we scale our team to the job.</p>
<ul class="ticks two"><li>{ic("check")}Homes &amp; condominiums</li><li>{ic("check")}Landed houses</li><li>{ic("check")}Offices</li><li>{ic("check")}Shops &amp; restaurants</li><li>{ic("check")}Clinics</li><li>{ic("check")}Property management</li></ul>
<div class="btns" style="margin-top:8px"><a class="btn btn-navy" href="aircond-services.html">Our services</a><a class="btn btn-line" href="contact.html">Contact us</a></div></div></div></section>"""
    body += sec_process(soft=True) + cta_band()
    return ("about.html", "About QHC Aircond & Electrical | KL & Selangor",
            "Learn about QHC Aircond & Electrical Service Enterprise (SSM JR0196399-P), aircond and electrical specialists serving Kuala Lumpur & Selangor.",
            body, [business_schema()])

def detail(anchor, icon, title, text, bullets, kind="ac"):
    lis = "".join(f'<li>{ic("check")}{b}</li>' for b in bullets)
    return f"""<article class="detail{' el' if kind == 'el' else ''} rv" id="{anchor}"><div class="ic">{ic(icon)}</div><div>
<h3>{title}</h3><p>{text}</p><ul class="ticks two">{lis}</ul>
<div class="btns"><a class="btn btn-wa" href="{wa(f'Hi QHC, I would like a quote for {title}.')}" target="_blank" rel="noopener">{ic("wa")}Quote for {title.lower()}</a></div></div></article>"""

def aircond():
    blocks = [
        detail("installation", "install", "Aircond Installation", "New unit installation or relocation, with neat work you won't mind looking at every day.",
               ["Wall-mounted, cassette and ceiling units", "Copper piping with proper insulation", "Bracket and outdoor unit mounting", "Drainage routing and test", "Dedicated power point if needed", "Full test run and handover"]),
        detail("chemical-wash", "wash", "Aircond Chemical Wash", "A deep clean that brings back cooling power and removes the source of bad smells.",
               ["Indoor unit dismantled", "Coil chemically cleaned", "Blower wheel washed", "Drain tray and pipe cleared", "Filters and panels washed", "Performance check after"]),
        detail("repair", "repair", "Aircond Repair", "Clear diagnosis first, then the fix. You approve the price before we replace any part.",
               ["Not cold or weak airflow", "Water leaking indoors", "Noisy or vibrating unit", "Unit won't switch on", "PCB, capacitor and fan motor", "Remote and sensor faults"]),
        detail("gas-top-up", "gas", "Gas Top Up", "We check for leaks before topping up, so the cooling lasts instead of fading again.",
               ["Pressure reading", "Leak inspection", "R32, R410A and R22", "Top up to spec", "Temperature check", "Advice if a leak repair is needed"]),
        detail("maintenance", "cal", "Maintenance &amp; General Service", "Regular servicing keeps units efficient and catches small problems early.",
               ["Filter and panel cleaning", "Drain flush", "Electrical and gas check", "Every 3 to 6 months", "Reminders for your next service", "Multi-unit plans"]),
        detail("commercial", "building", "Commercial Aircond Services", "Planned servicing and fast repairs for businesses that can't afford downtime.",
               ["Offices and shops", "Restaurants and clinics", "Cassette and ducted units", "After-hours by arrangement", "Maintenance schedules", "Condo management jobs"]),
    ]
    signs = [("temp", "Not cooling like before", "Usually a dirty coil or low gas."), ("drop", "Water dripping indoors", "Blocked drain or dirty tray."),
             ("smell", "Musty or bad smell", "Mould growing on coil and blower."), ("noise", "Rattling or loud noise", "Loose parts or failing fan motor."),
             ("money", "Electricity bill going up", "A dirty unit works harder for less."), ("power", "Unit trips or won't start", "Electrical or PCB fault.")]
    sg = "".join(f'<div class="sign glass rv">{ic(i)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in signs)
    body = page_hero("Aircond services in Kuala Lumpur &amp; Selangor", "Installation, chemical wash, repair, gas top up and maintenance for every major brand. Residential and commercial.", "Aircond Services", "installation.svg")
    body += f'<section class="band"><div class="wrap"><div class="head rv"><span class="kicker">{ic("fan")} Aircond services</span><h2>What we do</h2><p>Every job ends with a test run in front of you.</p></div><div class="grid" style="gap:18px">{"".join(blocks)}</div></div></section>'
    body += f'<section class="band dark why"><div class="wrap"><div class="head rv"><span class="kicker">{ic("warn")} Warning signs</span><h2>When to call us</h2><p>Any of these means your unit needs attention soon.</p></div><div class="signs">{sg}</div></div></section>'
    body += f'<section class="band soft"><div class="wrap"><div class="head rv"><span class="kicker">{ic("spark")} Chemical wash</span><h2>Before and after</h2></div><div style="max-width:860px">{ba_slider()}</div></div></section>'
    body += cta_band("Book your aircond service today", "Tell us your unit brand, horsepower and quantity for a fast quotation.")
    return ("aircond-services.html", "Aircond Installation, Chemical Wash & Repair | QHC KL & Selangor",
            "Aircond installation, chemical wash, repair, gas top up and maintenance in Kuala Lumpur & Selangor. All major brands. WhatsApp QHC for a free quote.",
            body, [business_schema()])

def electrical_page():
    blocks = [
        detail("installation", "bolt", "Electrical Installation", "Safe, tidy wiring for new homes, renovations and new appliances.",
               ["Power points and sockets", "Dedicated aircond power lines", "Lighting and switches", "Ceiling fans", "Water heaters", "Trunking and conduit"], "el"),
        detail("repair", "plug", "Electrical Repair", "We find the fault properly instead of just resetting the breaker.",
               ["Tripping DB or RCCB", "Short circuits", "Partial or no power", "Burnt sockets and switches", "Faulty wiring", "Appliance circuit checks"], "el"),
        detail("db-board", "power", "DB Board &amp; Breakers", "Upgrades and replacements for older or overloaded distribution boards.",
               ["DB box replacement", "MCB and RCCB upgrades", "Load balancing", "Labelling of circuits", "Earth leakage testing", "Safety inspection"], "el"),
        detail("lighting", "light", "Lighting &amp; Fans", "Upgrade to modern lighting and quiet ceiling fans.",
               ["LED downlights", "Track and pendant lights", "Outdoor lighting", "Ceiling fan installation", "Dimmer switches", "Fan regulator replacement"], "el"),
        detail("commercial-electrical", "building", "Commercial Electrical", "Electrical work for shops, offices and restaurants.",
               ["Shop fit-out wiring", "Additional power points", "Lighting upgrades", "Fault finding", "Kitchen equipment points", "Maintenance visits"], "el"),
        detail("heater", "heater", "Water Heater Installation", "Instant and storage water heaters with proper isolation.",
               ["Instant heaters", "Storage heaters", "Dedicated breaker", "Isolator switch", "Earthing check", "Replacement of old units"], "el"),
    ]
    body = page_hero("Electrical services you can trust", "Wiring, repairs, DB boards and lighting for homes and businesses across Kuala Lumpur and Selangor.", "Electrical Services", "electrical.svg")
    body += f'<section class="band"><div class="wrap"><div class="head rv"><span class="kicker">{ic("bolt")} Electrical services</span><h2>What we do</h2><p>Every circuit is tested before we leave.</p></div>'
    body += f'<div class="note rv" style="margin-bottom:22px">{ic("warn")}<span>If you smell burning, see sparks or a breaker keeps tripping, switch off the main breaker and WhatsApp us right away. Do not keep resetting it.</span></div>'
    body += f'<div class="grid" style="gap:18px">{"".join(blocks)}</div></div></section>'
    body += sec_process(soft=True) + cta_band("Electrical problem at home or work?", "Send us a photo of your DB board or the faulty point for a quick quote.")
    return ("electrical-services.html", "Electrical Installation & Repair | QHC KL & Selangor",
            "Electrical installation and repair in Kuala Lumpur & Selangor: wiring, tripping DB, power points, lighting, water heaters. WhatsApp QHC for a free quote.",
            body, [business_schema()])

def gallery():
    filters = [("all", "All work"), ("wash", "Chemical wash"), ("install", "Installation"), ("electrical", "Electrical"), ("done", "Completed work")]
    fb = "".join(f'<button class="chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>' for k, t in filters)
    items = "".join(f'<figure class="gitem rv" data-cat="{cat}" role="button" tabindex="0"><span class="sample">Sample</span><img src="assets/img/{f}" alt="{t}" loading="lazy"><figcaption>{t}<small>{c}</small></figcaption></figure>' for f, t, c, cat in GALLERY)
    body = page_hero("Our work, before and after", "Chemical wash results, installations, electrical projects and completed jobs from across the Klang Valley.", "Gallery", "after-wash.svg")
    body += f'<section class="band soft"><div class="wrap gal">{ba_slider()}<div class="gal-side rv d1"><span class="kicker">{ic("spark")} Chemical wash</span><h3>Drag to see the difference</h3><p>Dirt and mould build up on the coil over months of use. A chemical wash removes it, restoring airflow and cooling.</p><a class="btn btn-wa" href="{wa("Hi QHC, I would like to book a chemical wash.")}" target="_blank" rel="noopener" style="width:max-content">{ic("wa")}Book a chemical wash</a></div></div></section>'
    body += f'<section class="band"><div class="wrap"><div class="head rv"><span class="kicker">{ic("install")} Projects</span><h2>Completed work</h2></div><div class="filters rv">{fb}</div><div class="gitems">{items}</div></div></section>'
    body += f'<div class="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><button aria-label="Close">{ic("x")}</button><figure><img src="" alt=""><figcaption></figcaption></figure></div>'
    body += cta_band()
    return ("gallery.html", "Gallery: Aircond & Electrical Work | QHC KL & Selangor",
            "Before and after chemical wash results, aircond installations and electrical projects by QHC in Kuala Lumpur & Selangor.",
            body, [business_schema()])

def reviews():
    body = page_hero("Customer reviews", "Trusted by 500+ happy customers across Kuala Lumpur and Selangor.", "Reviews")
    body += f"""<section class="band soft"><div class="wrap">
<div class="rv-sum rv">{GOOGLE.replace('<svg', '<svg style="width:56px;height:56px"')}
<div><div class="big"><span data-count="500">500</span>+<small>happy customers served</small></div></div>
<div class="btns"><a class="btn btn-navy" href="https://www.google.com/search?q={urllib.parse.quote(BIZ)}" target="_blank" rel="noopener">Read us on Google</a><a class="btn btn-amber" href="https://www.google.com/search?q={urllib.parse.quote(BIZ + ' reviews')}" target="_blank" rel="noopener">{ic("star")}Write a review</a></div></div>
<div class="grid g3">{review_cards()}</div>
<div class="note rv" style="margin-top:24px">{ic("star")}<span>These cards are placeholders. Replace them with your real Google reviews, or connect a Google Reviews widget so new reviews appear automatically.</span></div>
</div></section>"""
    body += sec_process() + cta_band("Join our 500+ happy customers", "WhatsApp us today for a free quotation.")
    return ("reviews.html", "Customer Reviews | QHC Aircond & Electrical",
            "Read customer reviews of QHC Aircond & Electrical Service Enterprise, trusted by 500+ customers in Kuala Lumpur & Selangor.",
            body, [business_schema()])

def faq():
    all_items = list(FAQ_HOME)
    blocks = f'<h3 class="faq-cat">Popular questions</h3><div class="acc">{acc(FAQ_HOME)}</div>'
    for cat, items in FAQ_MORE.items():
        all_items += items
        blocks += f'<h3 class="faq-cat">{cat}</h3><div class="acc">{acc(items, False)}</div>'
    body = page_hero("Frequently asked questions", "Prices, timing, warranty, brands and booking. Everything you need to know before you WhatsApp us.", "FAQ")
    body += f"""<section class="band"><div class="wrap faq-wrap">
<div class="faq-aside rv"><div class="help"><b>Didn't find your answer?</b><p>Send us a WhatsApp with a photo of your unit or DB board. We usually reply within minutes during business hours.</p>
<a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}Ask on WhatsApp</a><a class="btn btn-glass" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div>
<div class="rv d1" style="display:grid;gap:12px">{blocks}</div></div></section>"""
    body += cta_band()
    return ("faq.html", "FAQ: Aircond Chemical Wash Price, Installation & Warranty | QHC",
            "Answers on aircond chemical wash prices, installation time, warranty, same-day service and supported brands in Kuala Lumpur & Selangor.",
            body, [business_schema(), faq_schema(all_items)])

def contact():
    body = page_hero("Contact QHC", "WhatsApp is the fastest way to reach us. Free quotation for all aircond and electrical jobs.", "Contact")
    body += f"""<section class="band soft"><div class="wrap">
<div class="contact"><div class="rv">{contact_cards()}</div><div class="rv d1">{quote_form()}</div></div>
{mapbox()}</div></section>"""
    body += sec_areas() + cta_band()
    return ("contact.html", "Contact QHC Aircond & Electrical | WhatsApp +60 11-2119 4462",
            "Contact QHC Aircond & Electrical for aircond and electrical services in Kuala Lumpur & Selangor. WhatsApp or call +60 11-2119 4462 for a free quote.",
            body, [business_schema()])

def write_page(spec):
    fname, title, desc, body, schemas = spec
    html = head(title, desc, fname, schemas) + header(fname) + f'<main id="main">{body}</main>' + footer()
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)
    return fname

def extras():
    fav = LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')
    with open(os.path.join(OUT, "assets/img/favicon.svg"), "w") as f:
        f.write(fav)
    base = SITE_URL or "https://YOUR-DOMAIN"
    urls = "".join(f"<url><loc>{base}/{'' if h == 'index.html' else h}</loc></url>" for h, _ in NAV)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")

if __name__ == "__main__":
    pages = [write_page(p()) for p in (home, about, aircond, electrical_page, gallery, reviews, faq, contact)]
    extras()
    print("built", pages)
