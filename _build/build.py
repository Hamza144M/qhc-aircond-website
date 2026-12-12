"""Build the QHC static site: python3 _build/build.py  (writes HTML into the repo root)."""
import json, os, re, urllib.parse, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)  # repo root

# ------------------------------------------------------------------ business details
BIZ = "QHC Aircond Services Enterprise"
SHORT = "QHC Aircond Services"
SSM = "JR0196399-P"
PHONE_DISPLAY = "+60 11-2119 4462"
PHONE_TEL = "+601121194462"
WA_NUM = "601121194462"
EMAIL = "info@qhcaircond.com"            # PLACEHOLDER: replace with the real email
HOURS = "Mon to Sun, 9:00 AM to 7:00 PM"   # PLACEHOLDER: replace with real hours
HOURS_SCHEMA = "Mo-Su 09:00-19:00"         # keep in step with HOURS
FACEBOOK = "https://www.facebook.com/profile.php?id=61590520598936"
FB_REVIEWS = FACEBOOK + "&sk=reviews"
SITE_URL = "https://hamza144m.github.io/qhc-aircond-website"  # change to e.g. https://www.qhcaircond.com once you have a domain (no trailing slash)
AREAS = ["Kuala Lumpur", "Selangor", "Petaling Jaya", "Shah Alam", "Subang Jaya", "Klang", "Puchong", "Cheras", "Kajang"]
AREAS_KL = ["Bukit Bintang", "KLCC", "Cheras", "Kepong", "Setapak", "Wangsa Maju", "Bangsar", "Mont Kiara", "Sri Petaling", "Bukit Jalil", "Ampang", "Segambut"]
AREAS_SEL = ["Petaling Jaya", "Shah Alam", "Subang Jaya", "Klang", "Puchong", "Kajang", "Bangi", "Seri Kembangan", "Cyberjaya", "Rawang", "Selayang", "Sungai Buloh"]

def wa(text="Hi QHC, I'd like to enquire about your aircond service."):
    return f"https://wa.me/{WA_NUM}?text=" + urllib.parse.quote(text)

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

# ------------------------------------------------------------------ icons
P = {
 "wa": '<path fill="currentColor" stroke="none" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/>',
 "phone": '<path d="M5 3h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 7.1 7.1l1.4-2.3L21 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>',
 "fbo": '<path d="M15 3h-2.5A3.5 3.5 0 0 0 9 6.5V9H7v3.5h2V21h3.5v-8.5H15l.5-3.5h-3V7a1 1 0 0 1 1-1H15z"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "fire": '<path d="M12 22c4 0 7-2.8 7-6.8 0-3.6-2.4-5.6-4-8.2-.6 2-1.8 3-3 3.4.4-3.2-1-6.4-3.6-8.4.2 3.6-1.8 5.6-3.2 7.8C4.4 11.6 5 13.4 5 15.2 5 19.2 8 22 12 22z"/>',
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
 "snow": '<path d="M12 2.5v19M3.8 7.2l16.4 9.6M3.8 16.8l16.4-9.6M9.5 4l2.5 2 2.5-2M9.5 20l2.5-2 2.5 2"/>',
 "overhaul": '<rect x="2.5" y="4" width="19" height="7" rx="2"/><path d="M5 8h14"/><path d="M7 14l-2 2 2 2M17 14l2 2-2 2M5 16h14"/>',
 "move": '<rect x="2.5" y="3.5" width="11" height="5" rx="1.5"/><rect x="10.5" y="15.5" width="11" height="5" rx="1.5"/><path d="M8 10.5c0 4 3 5 8 5M13.5 12.5l2.5 3-3 2"/>',
 "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21M8 10.5h5M10.5 8v5"/>',
 "vrv": '<rect x="2.5" y="5" width="9" height="14" rx="1.5"/><rect x="12.5" y="5" width="9" height="14" rx="1.5"/><circle cx="7" cy="10.5" r="3"/><circle cx="17" cy="10.5" r="3"/><path d="M4.5 16h5M14.5 16h5"/>',
 "factory": '<path d="M2.5 21V11l5 3v-3l5 3v-3l5 3V4h4v17zM2.5 21h19"/><path d="M7 17.5h2M12 17.5h2"/>',
 "hotel": '<path d="M4 21V3.5h16V21M2.5 21h19M10 21v-4h4v4"/><path d="M8 7.5h2M14 7.5h2M8 11.5h2M14 11.5h2"/>',
 "school": '<path d="M12 3L2.5 8 12 13l9.5-5z"/><path d="M6 10v5.5c0 1.5 2.7 3 6 3s6-1.5 6-3V10M21.5 8v6"/>',
 "office": '<rect x="3.5" y="3" width="17" height="18" rx="1.5"/><path d="M7.5 7h2M11 7h2M14.5 7h2M7.5 11h2M11 11h2M14.5 11h2M7.5 15h2M14.5 15h2M10.5 21v-4h3v4"/>',
 "fan": '<circle cx="12" cy="12" r="2"/><path d="M12 10c0-4 1-7 4-7s2.5 4-2 7M14 12c4 0 7 1 7 4s-4 2.5-7-2M12 14c0 4-1 7-4 7s-2.5-4 2-7M10 12c-4 0-7-1-7-4s4-2.5 7 2"/>',
}

def pic(f, alt, sizes="(min-width:900px) 33vw, 92vw", lazy=True, extra=""):
    """<img> for an SVG illustration or a real photo (name without extension -> responsive webp)."""
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    if "." in f:
        return f'<img src="assets/img/{f}" alt="{alt}"{ld} width="1200" height="900"{extra}>'
    return (f'<img src="assets/img/{f}-{PHOTO_WIDTHS.get(f, (800,))[-1]}.webp" srcset="{srcset(f)}" '
            f'sizes="{sizes}" alt="{alt}"{ld} width="1200" height="1400"{extra}>')

PHOTO_WIDTHS = {"job-before-after-wash": (480, 800, 1254), "job-install-indoor": (444,), "job-install-outdoor": (444,), "job-overhaul-1": (394,), "job-overhaul-2": (480, 800), "job-overhaul-3": (480, 800), "job-outdoor-repair": (480, 800), "job-gauge-check": (480, 720), "job-cassette-store": (480, 800), "job-dirty-cassette-blower": (480, 720), "job-dirty-cassette-coil": (480, 800), "job-dirty-wall-unit": (480, 800), "job-dirty-drain-tray": (480, 800), "job-cassette-tray-removed": (480, 800), "job-cassette-wash-pharmacy": (480, 768), "job-outdoor-high-ladder": (480, 800), "job-vacuum-pump": (480, 720), "job-multi-unit-balcony": (480, 800), "job-clean-coil": (480, 720), "job-office-cassette": (480, 800)}  # default (480, 800, 1200)

def srcset(f):
    return ", ".join(f"assets/img/{f}-{w}.webp {w}w" for w in PHOTO_WIDTHS.get(f, (480, 800, 1200)))

def badge(f):
    return '' if "." not in f else '<span class="sample">Sample</span>'

def ic(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')

LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#0570CC"/><stop offset="1" stop-color="#0A2958"/></linearGradient></defs>'
        '<rect width="48" height="48" rx="13" fill="url(#lg)"/>'
        '<g stroke="#fff" stroke-width="2.6" stroke-linecap="round" fill="none"><path d="M24 10v28M11.9 17l24.2 14M11.9 31l24.2-14"/>'
        '<path d="M20.5 11.5L24 14l3.5-2.5M20.5 36.5L24 34l3.5 2.5"/></g>'
        '<circle cx="24" cy="24" r="4.2" fill="#FBAB04" stroke="#0A2958" stroke-width="1.4"/></svg>')

LOGO_IMG = '<img class="logo" src="assets/img/logo.webp" alt="QHC Aircond Services logo" width="48" height="48">'

FB = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#1877F2"/>'
      '<path fill="#fff" d="M13.4 19.5v-6h2l.3-2.4h-2.3V9.6c0-.7.2-1.2 1.2-1.2h1.3V6.3a17 17 0 0 0-1.9-.1c-1.9 0-3.2 1.2-3.2 3.3v1.7H8.7v2.4h2.1v6z"/></svg>')

GOOGLE = ('<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.1H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.6-.4-3.9z"/>'
          '<path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/>'
          '<path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/>'
          '<path fill="#1976D2" d="M43.6 20.1H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.6-.4-3.9z"/></svg>')

# ------------------------------------------------------------------ content
# Services: key/anchor, icon, title, short text, group ("home" or "comm"), tag, price note, detail bullets
SERVICES = [
 ("aircond-service", "fan", "Aircond Service", "General servicing that cleans the filters, panels and drain and checks every part, so your unit keeps cooling well.", "home", "", "",
  ["Filter and front panel wash", "Indoor coil spray clean", "Drain pipe flush", "Gas pressure check", "Fan motor and PCB check", "Test run and report"]),
 ("chemical-wash", "wash", "Chemical Wash", "Indoor unit dismantled and the coil, blower and drain tray chemically cleaned. Colder air, lower bills, no bad smell.", "home", "Most booked", "From RM85",
  ["Chemical wash, indoor to outdoor", "FREE gas top-up, 20 PSI", "Additional gas RM1 per PSI", "Drain tray and pipe checked", "Filters and panels washed", "Cooling performance check"]),
 ("chemical-overhaul", "overhaul", "Chemical Overhaul", "The deepest clean: the indoor unit is taken down and fully stripped so every part is washed, inside and out.", "home", "", "",
  ["Unit taken off the wall", "Full strip down", "Coil, blower and casing soaked", "Mould and slime removed", "Reassembled and remounted", "Best for very dirty or smelly units"]),
 ("installation", "install", "Aircond Installation", "New wall-mounted and cassette units installed with neat piping, proper brackets and a full test run before we leave.", "home", "", "From RM195",
  ["FREE 8ft copper pipe", "FREE 8ft electrical wiring", "FREE 8ft PVC drain pipe", "Optional outdoor bracket RM60", "1.0HP to 3.0HP, wall-mounted and cassette", "Full test run and handover"]),
 ("relocation", "move", "Aircond Relocation", "Moving house or renovating? We dismantle, pump down the gas safely and reinstall your unit at the new spot.", "home", "", "Dismantling RM80",
  ["Gas pumped down safely", "Indoor and outdoor units removed", "New piping where needed", "Reinstalled at new location", "Leak and pressure test", "Old wall holes tidied"]),
 ("repair", "repair", "Aircond Repair", "Not cold, noisy or not switching on? We find the fault and fix it, and you approve the price before any part is replaced.", "home", "", "",
  ["Not cold or weak airflow", "Noisy or vibrating unit", "Unit won't switch on", "PCB and capacitor faults", "Fan motor replacement", "Remote and sensor faults"]),
 ("gas-top-up", "gas", "Gas Top Up", "Pressure check, leak inspection and refrigerant top up for R32, R410A and R22 units to bring back full cooling.", "home", "", "",
  ["Pressure reading", "Leak inspection first", "R32, R410A and R22", "Top up to spec", "Outlet temperature check", "Advice if a leak repair is needed"]),
 ("water-leakage-repair", "drop", "Water Leakage Repair", "Water dripping from the indoor unit? We clear blocked drains, fix trays and correct the slope so it stays dry.", "home", "", "",
  ["Blocked drain pipe cleared", "Drain tray cleaned or fixed", "Unit levelling", "Drain pipe re-routing", "Insulation repair", "Leak test after"]),
 ("troubleshooting", "search", "Troubleshooting", "Strange noise, bad smell, tripping or error codes? We diagnose the real cause and explain it in plain words.", "home", "", "",
  ["Error code reading", "PCB and component tests", "Gas and pressure checks", "Airflow and sensor checks", "Clear diagnosis report", "Quotation before repair"]),
 ("vrv-service", "vrv", "VRV Service", "Servicing, troubleshooting and repair of Daikin VRV multi-unit systems for offices, shops and buildings.", "comm", "Commercial", "",
  ["Outdoor condenser servicing", "Indoor unit cleaning", "Error code diagnosis", "Refrigerant and pressure checks", "Controller checks", "Planned maintenance"]),
 ("vrf-service", "vrv", "VRF Service", "Maintenance and repair of VRF systems from all major brands, with minimum disruption to your business.", "comm", "Commercial", "",
  ["All major VRF brands", "Condenser and coil cleaning", "Fault finding", "Leak detection", "Branch box checks", "After-hours by arrangement"]),
 ("commercial-maintenance", "building", "Commercial Aircond Maintenance", "Scheduled maintenance contracts for businesses that can't afford downtime, with service records for every unit.", "comm", "", "",
  ["Monthly or quarterly visits", "Service records per unit", "Priority breakdown response", "Cassette, ducted and split units", "Multi-site coverage", "Single point of contact"]),
 ("office-aircond-service", "office", "Office Aircond Service", "Keep staff comfortable and productive with cassette and ceiling unit servicing done before or after office hours.", "comm", "", "",
  ["Cassette and ceiling units", "Before or after office hours", "Minimal disruption", "Server room units", "Meeting room units", "Maintenance schedules"]),
 ("factory-aircond-service", "factory", "Factory Aircond Service", "Servicing for production floors, warehouses and control rooms, including large-capacity and ducted systems.", "comm", "", "",
  ["Production floor units", "Warehouse and store rooms", "Control room cooling", "Ducted systems", "Dusty environment cleaning", "Planned shutdown servicing"]),
 ("hotel-aircond-service", "hotel", "Hotel Aircond Service", "Room-by-room servicing scheduled around occupancy, so guests stay comfortable and reviews stay positive.", "comm", "", "",
  ["Guest room units", "Lobby and function halls", "Scheduled around occupancy", "Quiet, tidy technicians", "Odour and leak prevention", "VRV and VRF systems"]),
 ("school-aircond-service", "school", "School Aircond Service", "Classroom, hall and office units serviced during holidays or after school hours for a healthy learning space.", "comm", "", "",
  ["Classrooms and halls", "Staff rooms and offices", "Holiday scheduling", "Clean, healthy airflow", "Multi-block campuses", "Service records for audits"]),
]
SVC_HOME = [s for s in SERVICES if s[4] == "home"]
SVC_COMM = [s for s in SERVICES if s[4] == "comm"]

PRICES = {  # exact prices from the client (RM)
 "Chemical Wash": [("Wall Mounted (all HP)", 85), ("Cassette", 170)],
 "Dismantling": [("All HP", 80)],
 "Installation": [("1.0HP", 195), ("1.5HP", 195), ("2.0HP", 250), ("2.5HP", 250), ("3.0HP", 280)],
}

REPAIRS = [  # wall-mounted repair price list, wording and prices exactly as sent by the client (Dec 2026)
 ("search", "Inspection &amp; Troubleshooting", [("Aircond Checking", "From RM80"), ("Error Code Checking", "From RM80"), ("Gas Leak Inspection", "From RM80"), ("Electrical Troubleshooting", "From RM80")]),
 ("repair", "Capacitor Replacement", [("Compressor Capacitor", "RM170"), ("Fan Motor Capacitor", "RM100")]),
 ("gas", "Gas Top-Up", [("R32 Gas", "From RM150"), ("R410A Gas", "From RM150"), ("R22 Gas", "From RM80"), ("Gas Leak Repair", "Quotation Required")]),
 ("drop", "Water Leakage Repair", [("Drain Pipe Cleaning", "From RM80"), ("Drain Pipe Replacement", "Quotation Required"), ("Water Leakage Troubleshooting", "From RM80")]),
 ("power", "Electrical &amp; PCB Repair", [("Wiring Repair", "From RM80"), ("Terminal / Connection Repair", "From RM80"), ("PCB Repair", "Quotation Required"), ("PCB Replacement", "Quotation Required")]),
 ("fan", "Compressor &amp; Fan Motor", [("Compressor Troubleshooting", "From RM80"), ("Outdoor Fan Motor Repair", "Quotation Required"), ("Fan Motor Replacement", "Quotation Required"), ("Compressor Replacement", "Quotation Required")]),
 ("temp", "Other Repair Services", [("Aircond Not Cooling", "From RM80 (Checking)"), ("Aircond Not Starting", "From RM80 (Checking)"), ("Aircond Keeps Turning Off", "From RM80 (Checking)"), ("Abnormal Noise", "From RM80 (Checking)")]),
]

INSTALL_FREE = ["8ft Copper Pipe", "8ft Electrical Wiring", "8ft PVC Drain Pipe"]  # free installation materials
INSTALL_OPTIONAL = [("Outdoor Bracket", 60)]

PROMOS = [  # promotions, wording from the client (Dec 2026)
 {"key": "wash", "title": "Aircond Chemical Wash Promotion", "price": 85, "unit": "per unit, all HP",
  "items": ["Chemical Wash (Indoor to Outdoor)", "FREE Gas Top-Up – 20 PSI", "Additional Gas: RM1 per PSI",
            "Indoor &amp; Outdoor Cleaning", "Drainage Checking", "Cooling Performance Checking"],
  "tagline": "No hidden charges! Honest Pricing | Quality Workmanship", "book": "RM85 chemical wash promotion"},
 {"key": "service", "title": "Aircond Service Promotion", "price": 250, "unit": "per unit, all HP",
  "items": ["Overall Aircond Service", "Chemical Wash (Indoor to Outdoor)", "Indoor &amp; Outdoor Cleaning", "FREE Gas Top-Up",
            "Drainage Checking", "Electrical Checking", "Cooling Performance Checking"],
  "tagline": "No hidden charges! Honest Pricing – No Surprise Charges!", "book": "RM250 aircond service promotion"},
]

WHY = [
 ("tech", "Professional Technicians", "Trained, experienced aircond technicians who explain the problem before they fix it."),
 ("fast", "Fast Response", "Quick replies on WhatsApp and same-day slots across KL and Selangor when available."),
 ("tag", "Transparent Pricing", "Chemical wash from RM85 and installation from RM195. You approve the price before any work begins."),
 ("gem", "Quality Materials", "Proper copper piping, insulation, brackets and genuine parts on every job."),
 ("spark", "Clean Workmanship", "Floors and furniture covered, tidy piping, and we clean up when we finish."),
 ("building", "Residential & Commercial", "From a single bedroom unit to VRV and VRF systems in offices, factories and hotels."),
 ("shield", "Warranty Available", "Workmanship warranty on installation and repair jobs for peace of mind."),
 ("headset", "Friendly Support", "Real people on WhatsApp and phone, before and after the job."),
]

STEPS = [
 ("chat", "WhatsApp Us", "Send your unit type, problem and location. Photos help."),
 ("quote", "Get a Clear Price", "We reply with the price and the earliest available slot."),
 ("van", "Technician Visits", "Our technician arrives on time, fully equipped, and protects your home."),
 ("thumb", "Cool Air Again", "Work is tested in front of you before we leave."),
]

FAQ_HOME = [
 ("How much is aircond chemical wash in KL?", "Our chemical wash promotion is RM85 per wall-mounted unit, for all HP, in Kuala Lumpur and Selangor. It covers indoor and outdoor cleaning, drainage and cooling checks, and a FREE gas top-up of 20 PSI; additional gas is RM1 per PSI. Cassette units are RM170. No hidden charges."),
 ("How much is aircond installation?", "Aircond installation is RM195 for 1.0HP and 1.5HP, RM250 for 2.0HP and 2.5HP, and RM280 for 3.0HP units. Every installation includes FREE installation materials: 8ft copper pipe, 8ft electrical wiring and 8ft PVC drain pipe. An outdoor bracket is optional at RM60. Longer piping is confirmed in your quotation before we start."),
 ("Do you service VRV and VRF systems?", "Yes. We service, troubleshoot and maintain VRV and VRF systems for offices, factories, hotels, schools and other commercial buildings across KL and Selangor."),
 ("Do you provide same day service?", "Yes, same-day aircond service is available in most parts of Kuala Lumpur and Selangor, subject to technician availability. WhatsApp us early in the day for the best chance of a same-day slot."),
 ("Do you provide warranty?", "Yes. Warranty is available on our installation and repair work, and new units also carry the manufacturer's warranty. Your quotation states exactly what is covered."),
 ("Which brands do you support?", "We service and install all major brands, including Daikin, Panasonic, Mitsubishi, York, Midea, Acson, Gree, LG, Samsung and Sharp, for both residential and commercial units."),
]
FAQ_MORE = {
 "Aircond service & repair": [
  ("What is the difference between general service, chemical wash and chemical overhaul?", "General service cleans the filters, panels and drain while the unit stays on the wall. Chemical wash goes further: we dismantle the indoor unit and chemically clean the coil, blower wheel and drain tray. Chemical overhaul is the deepest clean, where the unit is taken down and fully stripped so every part can be soaked and washed."),
  ("How often should I service my aircond?", "For homes, a general service every 3 to 6 months and a chemical wash every 6 to 12 months keeps most units running well. Units used all day, or in dusty or kitchen areas, need more frequent cleaning."),
  ("Why is my aircond leaking water?", "The most common cause is a blocked drain pipe or a dirty drain tray. Low refrigerant, a poorly sloped unit or a cracked tray can also cause leaks. Switch the unit off and WhatsApp us a photo; most leaks are fixed in one visit."),
  ("Why is my aircond not cold?", "Usually a dirty coil, clogged filter or low gas. We check pressure, airflow and components, then recommend a wash, gas top up or repair and tell you the price first."),
 ],
 "Pricing & installation": [
  ("What do your prices include?", "Prices are per unit. Chemical wash covers the indoor and outdoor unit, drainage checking, a cooling performance check and a FREE 20 PSI gas top-up (additional gas RM1 per PSI). Installation prices are for a standard installation; materials and any extra work, such as longer piping, are confirmed in your quotation before we start."),
  ("How long does installation take?", "A standard wall-mounted unit usually takes 2 to 4 hours, including bracket, piping, drainage and a test run. Longer piping runs or multiple units take longer, and we will tell you the expected time before we start."),
  ("Can you relocate my aircond when I move house?", "Yes. We pump down the gas, remove the indoor and outdoor units safely and reinstall them at your new location or a new spot in the same home."),
 ],
 "Commercial & VRV/VRF": [
  ("Do you offer maintenance contracts for businesses?", "Yes. We set up monthly or quarterly maintenance schedules for offices, factories, hotels, schools, shops and restaurants, with service records for every unit."),
  ("Can you work outside business hours?", "Yes. For offices, hotels and schools we can schedule work before or after operating hours, or during holidays, to keep disruption to a minimum."),
 ],
 "Booking": [
  ("How do I get a quotation?", "The fastest way is WhatsApp. Send your location, unit type and horsepower, quantity and a short description or photo of the problem, and we will reply with a free quotation."),
  ("Which areas do you cover?", "We cover Kuala Lumpur and Selangor, including Petaling Jaya, Shah Alam, Subang Jaya, Klang, Puchong, Cheras, Kajang and surrounding areas. Ask us on WhatsApp if your area is not listed."),
 ],
}

REVIEWS = [  # real Facebook recommendations (name shown with last-name initial), date, text, English translation or ""
 ("Muhd Farhan A.", "Sep 5", "Boleh dipercayai, pemasangan oky. Service oky", "Trustworthy, installation okay. Service okay."),
 ("MuFa R.", "Sep 5", "Great service, and very detail. Cheaper price too. Recommended.⭐⭐⭐⭐⭐", ""),
 ("Santhosh S.", "Sep 3", "very good service 👍...pasang Aircon good job...⭐⭐⭐⭐⭐", "Very good service... aircon installation, good job."),
 ("Yenn Y.", "Sep 3", "gud service..pekerja sgt baik kerja kemas dan bagus..ada sedikit masalah aircond dan mereka terus datang keesokan hari dan selesaikan dengan cepat dan bagus..will use this service from this shop again..",
  "Good service. The workers are very nice, neat and good. There was a small aircond problem and they came the very next day and fixed it quickly and well. Will use this service again."),
 ("Kam B.", "Sep 3", "Service memang bangus dan senang untuk berbincang.. ⭐⭐⭐⭐⭐", "The service is really good and they are easy to talk to."),
 ("Fiq A.", "Sep 2", "Kerja kemas,cepat dan berkualiti. ❤️", "Clean, fast and quality work."),
 ("Hasryzaidi J.", "Aug 30", "very good fast work..recomended", ""),
 ("Azhar Z.", "Aug 19", "5 star service. Very professional and work was very neat. Very satisfactory 👍👍👍", ""),
 ("Kontraktor Ubah Suai Rumah", "Aug 17", "perkhidmatan ok dan baik.", "Service is okay and good."),
 ("Shuhada S.", "Aug 17", "good service for aircond.", ""),
]
AV_COLORS = ["#0570CC", "#0A2958", "#E58A00", "#2E7D5B", "#6B4FBB", "#C2410C", "#0E7490", "#BE185D", "#4D7C0F", "#1D4ED8"]

GALLERY = [  # file, title, caption, category. A name without extension is a real photo: assets/img/<name>-<w>.webp (widths in PHOTO_WIDTHS)
("job-before-after-wash", "Chemical wash, before and after", "Wall-mounted unit, dirty coil to clean", "wash"),
 ("job-chemical-wash", "Chemical wash in progress", "Wash bag fitted, indoor unit being cleaned", "wash"),
 ("job-outdoor-service", "Outdoor unit gas check", "Pressure gauges on a Daikin condenser", "done"),
 ("job-office-cassette", "Office cassette service", "Floor covered, unit serviced during office hours", "commercial"),
 ("job-dirty-wall-unit", "Before cleaning: wall-mounted unit", "Dirty coil and stains from a blocked drain", "wash"),
 ("job-clean-coil", "After cleaning: wall-mounted coil", "Coil washed bright and clean", "wash"),
 ("job-cassette-wash-pharmacy", "Cassette chemical wash", "Wash bag fitted in a pharmacy, shelves covered", "commercial"),
 ("job-overhaul-3", "Chemical overhaul", "Unit fully stripped: blower, coil, casing and louvre", "overhaul"),
 ("job-overhaul-2", "Chemical overhaul, parts washed", "Every part cleaned before reassembly", "overhaul"),
 ("job-overhaul-1", "Chemical overhaul, unit dismantled", "Filters, coil and blower removed for deep cleaning", "overhaul"),
 ("job-dirty-cassette-coil", "Before cleaning: cassette coil", "Dust and mould built up on the coil", "wash"),
 ("job-dirty-cassette-blower", "Before cleaning: cassette blower", "Grime on the fan and drain tray", "wash"),
 ("job-dirty-drain-tray", "Before cleaning: cassette drain tray", "Sludge and dirty water in the tray", "wash"),
 ("job-cassette-store", "Cassette unit service", "Ceiling cassette serviced in a retail store", "commercial"),
 ("job-cassette-tray-removed", "Cassette drain tray removed", "Taken down for a full wash on site", "commercial"),
 ("job-multi-unit-balcony", "Multi-unit maintenance", "Row of condensers checked in one visit", "commercial"),
 ("job-vacuum-pump", "Vacuum and pressure test", "Vacuum pump and gauges on a new Daikin install", "install"),
 ("job-install-indoor", "Wall-mounted unit installed", "New indoor unit, neat and level", "install"),
 ("job-install-outdoor", "Outdoor unit installed", "Condenser on a wall bracket", "install"),
 ("job-outdoor-high-ladder", "High outdoor unit service", "Double-storey condenser reached safely", "done"),
 ("job-outdoor-repair", "Outdoor unit repair", "Daikin R32 condenser at a shoplot", "done"),
 ("job-gauge-check", "Pressure and current check", "Gauges and clamp meter for accurate diagnosis", "done"),
]

NAV = [("index.html", "Home"), ("about.html", "About Us"), ("aircond-services.html", "Aircond Services"),
       ("pricing.html", "Pricing"), ("gallery.html", "Gallery"), ("reviews.html", "Reviews"),
       ("faq.html", "FAQ"), ("contact.html", "Contact")]

# ------------------------------------------------------------------ schema
def absu(path=""):
    return f"{SITE_URL}/{path}" if SITE_URL else path

def offer(name, price=None):
    o = {"@type": "Offer", "itemOffered": {"@type": "Service", "name": name, "serviceType": "Air conditioning service",
                                            "areaServed": ["Kuala Lumpur", "Selangor"]}}
    if price is not None:
        o.update({"price": str(price), "priceCurrency": "MYR"})
    return o

def business_schema():
    offers = [offer(f"Aircond Chemical Wash ({k})", v) for k, v in PRICES["Chemical Wash"]]
    offers += [offer(f"Aircond Installation {k}", v) for k, v in PRICES["Installation"]]
    offers += [offer(f"Aircond Dismantling ({k})", v) for k, v in PRICES["Dismantling"]]
    offers += [offer(s[2]) for s in SERVICES if s[0] not in ("chemical-wash", "installation")]
    d = {
        "@context": "https://schema.org",
        "@type": "HVACBusiness",
        "@id": absu("#business"),
        "name": BIZ,
        "alternateName": "QHC Aircond",
        "description": "Aircond service, chemical wash, installation, repair, gas top up and VRV/VRF service in Kuala Lumpur and Selangor.",
        "telephone": PHONE_TEL,
        "email": EMAIL,
        "url": absu(""),
        "logo": absu("assets/img/logo.png"),
        "image": absu("assets/img/og-image.png"),
        "priceRange": "RM85 - RM280",
        "currenciesAccepted": "MYR",
        "identifier": {"@type": "PropertyValue", "name": "SSM", "value": SSM},
        "address": {"@type": "PostalAddress", "addressLocality": "Kuala Lumpur", "addressRegion": "Kuala Lumpur", "addressCountry": "MY"},
        "areaServed": [{"@type": "State", "name": "Kuala Lumpur"}, {"@type": "State", "name": "Selangor"}]
                      + [{"@type": "City", "name": a} for a in AREAS[2:]],
        "openingHours": HOURS_SCHEMA,
        "contactPoint": {"@type": "ContactPoint", "telephone": PHONE_TEL, "contactType": "customer service",
                         "areaServed": "MY", "availableLanguage": ["en", "ms", "zh"]},
        "sameAs": [FACEBOOK, f"https://wa.me/{WA_NUM}"],
        "knowsAbout": ["Aircond service", "Aircond chemical wash", "Aircond installation", "Aircond repair", "VRV aircond service", "VRF aircond service", "Commercial aircond maintenance"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Aircond Services", "itemListElement": offers},
    }
    return d

def website_schema():
    return {"@context": "https://schema.org", "@type": "WebSite", "name": BIZ, "url": absu(""), "inLanguage": "en-MY",
            "publisher": {"@id": absu("#business")}}

def crumb_schema(page, name):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": absu("")},
        {"@type": "ListItem", "position": 2, "name": name, "item": absu(page)}]}

def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

# ------------------------------------------------------------------ layout
def head(title, desc, page, schemas):
    url = absu("" if page == "index.html" else page)
    canon = f'<link rel="canonical" href="{url}">' if SITE_URL else ""
    if page == "index.html":
        preload = f'<link rel="preload" as="image" type="image/webp" imagesrcset="{srcset("job-outdoor-service")}" imagesizes="(min-width:1000px) 480px, 92vw" fetchpriority="high">\n'
    elif page in PAGE_PHOTOS:
        preload = f'<link rel="preload" as="image" type="image/webp" imagesrcset="{srcset(PAGE_PHOTOS[page][0])}" imagesizes="{PHERO_SIZES}" fetchpriority="high">\n'
    else:
        preload = ""
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    return f"""<!doctype html>
<html lang="en-MY">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="claude:viewport-fit-sides" content="cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0A2958">
<meta name="geo.region" content="MY-14">
<meta name="geo.placename" content="Kuala Lumpur">
{canon}
<meta property="og:type" content="website">
<meta property="og:locale" content="en_MY">
<meta property="og:site_name" content="{esc(BIZ)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{absu('assets/img/og-image.png')}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="QHC Aircond Services, aircond service in Kuala Lumpur and Selangor">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{absu('assets/img/og-image.png')}">
<link rel="icon" href="assets/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/jakarta.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
{preload}<link rel="stylesheet" href="assets/css/style.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def header(page):
    cur = ' aria-current="page"'
    items = "".join(f'<li><a href="{h}"{cur if h == page else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<header class="nav">
<div class="topbar"><div class="topbar-in">
<span>{ic("pin")}Kuala Lumpur &amp; Selangor</span><a href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a>
<span class="tb-r"><span>{ic("clock")}{HOURS}</span><a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="QHC on Facebook">{ic("fbo")}</a><a href="{wa()}" target="_blank" rel="noopener" aria-label="QHC on WhatsApp">{ic("wa")}</a></span>
</div></div>
<div class="nav-in">
<a class="brand" href="index.html">{LOGO_IMG}<span><b>QHC</b><small>Aircond Services</small></span></a>
<nav aria-label="Main"><ul class="links">{items}</ul></nav>
<a class="btn btn-wa nav-cta" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}WhatsApp</a>
<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">{ic("menu")}</button>
</div>
</header>
<div class="drawer" id="drawer"><ul>{items}</ul>
<div class="btns"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}WhatsApp Now</a><a class="btn btn-glass" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div>
"""

def cta_band(title="Aircond not cold? Get it fixed this week.", sub="Send us a WhatsApp with your location and unit type. Free quotation, fast reply."):
    return f"""<section class="band cta"><div class="wrap cta-in rv">
<div><h2>{title}</h2><p>{sub}</p></div>
<div class="btns"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}WhatsApp Now</a><a class="btn btn-amber" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a></div>
</div></section>"""

def footer():
    svc = "".join(f'<li><a href="aircond-services.html#{s[0]}">{s[2]}</a></li>' for s in SERVICES if s[0] in
                  ("aircond-service", "chemical-wash", "installation", "repair", "gas-top-up", "vrv-service", "vrf-service", "commercial-maintenance"))
    pages = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f"""<footer class="foot">
<div class="wrap foot-grid">
<div><a class="brand" href="index.html">{LOGO_IMG}<span><b>QHC</b><small>Aircond Services</small></span></a>
<p>Professional aircond service, chemical wash, installation, repair and VRV/VRF maintenance for homes and businesses across Kuala Lumpur and Selangor.</p>
<p style="margin-top:12px">{BIZ}<br>SSM: {SSM}</p></div>
<div><h2>Services</h2><ul>{svc}</ul></div>
<div><h2>Pages</h2><ul>{pages}</ul></div>
<div><h2>Get in touch</h2><ul class="foot-c">
<li>{ic("wa")}<a href="{wa()}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a></li>
<li>{ic("phone")}<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
<li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>{ic("clock")}<span>{HOURS}</span></li>
<li><span class="fbi">{FB}</span><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook page</a></li>
<li>{ic("pin")}<span>Kuala Lumpur &amp; Selangor</span></li>
</ul></div>
</div>
<div class="wrap foot-bot"><span>&copy; <span data-year>2026</span> {BIZ} (SSM {SSM}). All rights reserved.</span><span>Aircond service, chemical wash, installation, repair and VRV/VRF service in Kuala Lumpur &amp; Selangor.</span></div>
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

def hero_fx():
    flakes = "".join(f'<i style="--x:{x}%;--d:{d}s;--t:{t}s;--s:{sz}px"></i>' for x, d, t, sz in
                     ((8, 0, 14, 10), (18, 3, 18, 7), (31, 6, 16, 12), (44, 1.5, 20, 8), (56, 8, 15, 11), (63, 4, 19, 6),
                      (72, 10, 17, 9), (81, 2.5, 21, 13), (90, 7, 16, 7), (96, 5, 18, 10)))
    airflow = "".join(f'<path d="M-40 {y} C 260 {y-60}, 520 {y+60}, 820 {y} S 1380 {y-50}, 1680 {y}" style="--o:{o}s"/>' for y, o in ((180, 0), (260, 1.2), (340, 2.4), (420, 3.6)))
    return f'<div class="hero-fx" aria-hidden="true"><svg class="airflow" viewBox="0 0 1600 600" preserveAspectRatio="none">{airflow}</svg><div class="flakes">{flakes}</div></div>'

PAGE_PHOTOS = {  # page -> (photo, alt) shown in the top banner
 "about.html": ("job-outdoor-repair", "QHC technician repairing a Daikin outdoor aircond unit at a shoplot"),
 "aircond-services.html": ("job-cassette-wash-pharmacy", "QHC technician doing a cassette aircond chemical wash in a pharmacy"),
 "pricing.html": ("job-vacuum-pump", "Vacuum pump and pressure gauges during a Daikin aircond installation"),
 "gallery.html": ("job-overhaul-3", "Aircond indoor unit fully stripped for a chemical overhaul"),
 "reviews.html": ("job-outdoor-high-ladder", "QHC technician servicing a double-storey outdoor aircond unit"),
 "faq.html": ("job-gauge-check", "Pressure gauges and clamp meter used to diagnose an aircond"),
 "contact.html": ("job-cassette-store", "QHC technician servicing a ceiling cassette aircond in a retail store"),
}
PHERO_SIZES = "(min-width:960px) 460px, 92vw"

def page_hero(title, sub, crumb, page, second=("contact.html#quote", "Get Free Quote")):
    photo, alt = PAGE_PHOTOS[page]
    return f"""<section class="phero">
{hero_fx()}
<div class="phero-in"><div class="phero-copy">
<ol class="crumbs"><li><a href="index.html">Home</a></li><li aria-current="page">{crumb}</li></ol>
<h1>{title}</h1><p>{sub}</p>
<div class="btns"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}WhatsApp Now</a><a class="btn btn-glass" href="{second[0]}">{second[1]}</a></div>
</div>
<figure class="hero-photo phero-photo">{pic(photo, alt, PHERO_SIZES, lazy=False)}</figure>
</div></section>"""

# ------------------------------------------------------------------ sections
def svc_card(s, i):
    key, icon, t, d, grp, tag, price = s[:7]
    tg = f'<span class="tag">{tag}</span>' if tag else ""
    pr = f'<a class="price-pill" href="pricing.html">{price}</a>' if price else ""
    return f"""<article class="svc rv d{i % 3}">{tg}
<div class="ic">{ic(icon)}</div><h3><a href="aircond-services.html#{key}">{t}</a></h3><p>{d}</p>{pr}
<a class="more" href="{wa(f'Hi QHC, I would like a quote for {t}.')}" target="_blank" rel="noopener">WhatsApp for a quote {ic("arrow")}</a></article>"""

def sec_services():
    cards = "".join(svc_card(s, i) for i, s in enumerate(SVC_HOME))
    return f"""<section class="band" id="services"><div class="wrap">
<div class="head center rv"><span class="kicker">{ic("fan")} Our aircond services</span><h2>Complete aircond care for homes in KL &amp; Selangor</h2>
<p>Servicing, chemical wash, installation and repair for every major brand. Clear prices, tested in front of you.</p></div>
<div class="grid g3">{cards}</div>
<div class="center-cta rv"><a class="btn btn-navy" href="aircond-services.html">All aircond services</a><a class="btn btn-line" href="pricing.html">{ic("tag")}See our prices</a></div>
</div></section>"""

def sec_commercial():
    vrv = "".join(f"""<div class="glass vrv-card rv d{i}"><div class="ic">{ic(s[1])}</div><div><h3>{s[2]}</h3><p>{s[3]}</p></div></div>""" for i, s in enumerate(SVC_COMM[:2]))
    sectors = "".join(f'<a class="sector rv d{i % 4}" href="aircond-services.html#{s[0]}">{ic(s[1])}<span>{s[2].replace(" Aircond Service", "").replace("Commercial Aircond Maintenance", "Maintenance Contracts")}</span></a>' for i, s in enumerate(SVC_COMM[2:]))
    return f"""<section class="band dark why" id="commercial"><div class="wrap comm">
<div class="comm-copy"><div class="head rv"><span class="kicker">{ic("vrv")} Commercial VRV / VRF solutions</span><h2>Aircond maintenance for offices, factories, hotels and schools</h2>
<p>Planned maintenance, fast breakdown response and VRV / VRF expertise for businesses across Kuala Lumpur and Selangor, scheduled around your operating hours.</p></div>
<div class="vrv-grid">{vrv}</div>
<div class="sectors">{sectors}</div>
<div class="btns rv"><a class="btn btn-wa" href="{wa('Hi QHC, I would like a quotation for commercial aircond maintenance (VRV/VRF).')}" target="_blank" rel="noopener">{ic("wa")}Request a site visit</a><a class="btn btn-glass" href="aircond-services.html#commercial">Commercial services</a></div></div>
<div class="comm-media rv d1">{pic("job-cassette-store", "QHC technician servicing a ceiling cassette aircond in a retail store", "(min-width:960px) 40vw, 92vw")}</div>
</div></section>"""

def promo_card(pr, i):
    ticks = "".join(f"<li>{ic('check')}<span>{t}</span></li>" for t in pr["items"])
    msg = f"Hi QHC, I would like to book the {pr['book']}. Number of units / HP: "
    return f"""<article class="promo rv d{i}" id="promo-{pr['key']}">
<span class="promo-tag">{ic("fire")} Promotion</span>
<h3>{pr["title"]}</h3>
<p class="promo-price"><span>Only</span><b>RM{pr["price"]}</b><small>{pr["unit"]}</small></p>
<ul class="promo-list">{ticks}</ul>
<p class="promo-hc">{ic("shield")}{pr["tagline"]}</p>
<a class="btn btn-wa" href="{wa(msg)}" target="_blank" rel="noopener">{ic("wa")}Book on WhatsApp</a>
</article>"""

def promo_band():
    cards = "".join(promo_card(pr, i) for i, pr in enumerate(PROMOS))
    return f"""<section class="promo-wrap" id="promo"><div class="wrap">
<div class="head center rv"><span class="kicker">{ic("fire")} Promotions</span><h2>Aircond promotions, all HP</h2><p>One fixed price per unit. No hidden charges.</p></div>
<div class="promo-grid">{cards}</div></div></section>"""

def sec_why():
    cards = "".join(f'<div class="glass why-card rv d{i % 4}"><div class="ic">{ic(icn)}</div><h3>{t}</h3><p>{d}</p></div>' for i, (icn, t, d) in enumerate(WHY))
    return f"""<section class="band soft why-l"><div class="wrap">
<div class="head center rv"><span class="kicker">{ic("shield")} Why choose QHC</span><h2>The aircond specialist KL &amp; Selangor homes and businesses trust</h2></div>
<div class="grid g4">{cards}</div></div></section>"""

def ba_slider():
    def im(n, alt):
        return (f'<img class="{n}" src="assets/img/ba-{n}-1254.webp" srcset="assets/img/ba-{n}-640.webp 640w, assets/img/ba-{n}-1254.webp 1254w" '
                f'sizes="(min-width:1300px) 1240px, 94vw" alt="{alt}" loading="lazy" decoding="async" width="1254" height="372">')
    return f"""<div class="ba wide rv">
{im("before", "Wall-mounted aircond coil before chemical wash, black with dust and mould")}
{im("after", "The same aircond coil after QHC chemical wash, clean with clear fins")}
<span class="lbl l">Before</span><span class="lbl r">After</span><span class="handle"></span>
<input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after chemical wash">
</div>"""

def sec_gallery():
    items = "".join(f"""<figure class="car-item">{badge(f)}{pic(f, t, "(min-width:960px) 280px, (min-width:560px) 40vw, 78vw")}<figcaption><b>{t}</b><small>{c}</small></figcaption></figure>"""
                    for f, t, c, _ in GALLERY[1:13])
    return f"""<section class="band soft" id="gallery"><div class="wrap">
<div class="head rv"><span class="kicker">{ic("spark")} Before &amp; after</span><h2>Aircond chemical wash: see the difference</h2></div>
<div class="gal">{ba_slider()}
<div class="gal-side rv d1"><h3>Real results, not promises</h3><p>Drag the slider to compare. Below are installation, VRV/VRF and completed aircond projects from across KL and Selangor.</p>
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
    s += '<path d="M282 86 C 320 70, 360 84, 362 116 C 364 150, 340 172, 310 170 C 280 168, 262 150, 264 122 C 266 104, 270 92, 282 86 Z" fill="rgba(5,112,204,.12)" stroke="rgba(112,192,229,.5)" stroke-width="1.5"/>'
    roads = [("Klang", "Shah Alam"), ("Shah Alam", "Petaling Jaya"), ("Petaling Jaya", "Kuala Lumpur"), ("Kuala Lumpur", "Cheras"),
             ("Cheras", "Kajang"), ("Subang Jaya", "Puchong"), ("Shah Alam", "Subang Jaya"), ("Subang Jaya", "Petaling Jaya"), ("Puchong", "Kajang")]
    for a, b in roads:
        (x1, y1), (x2, y2) = pts[a], pts[b]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 10
        s += f'<path d="M{x1} {y1} Q{mx:.0f} {my:.0f} {x2} {y2}" fill="none" stroke="#70C0E5" stroke-opacity=".35" stroke-width="2" stroke-dasharray="5 6"/>'
    for name, (lat, lng, dx, dy, anchor) in PINS.items():
        x, y = pts[name]
        s += (f'<g class="pin{" on" if name == "Kuala Lumpur" else ""}" data-pin="{name}" tabindex="0" role="button" aria-label="{name}">'
              f'<circle class="halo" cx="{x}" cy="{y}" r="14"/><circle class="core" cx="{x}" cy="{y}" r="7"/>'
              f'<text x="{x+dx}" y="{y+dy}" text-anchor="{anchor}">{name}</text></g>')
    return s + "</svg>"

def sec_areas():
    chips = "".join(f'<button class="chip" data-area="{a}" aria-pressed="{"true" if a == "Kuala Lumpur" else "false"}">{ic("pin")}{a}</button>' for a in AREAS)
    kl = ", ".join(AREAS_KL); sel = ", ".join(AREAS_SEL)
    return f"""<section class="band" id="areas"><div class="wrap areas">
<div class="map rv">{map_svg()}<div class="map-legend"><span>Tap a town to check coverage</span><span>Klang Valley</span></div></div>
<div class="rv d1"><div class="head" style="margin-bottom:0"><span class="kicker">{ic("pin")} Service areas</span><h2>Aircond service across Kuala Lumpur &amp; Selangor</h2>
<p>Our technicians cover the whole Klang Valley every day. Pick your area to book a visit.</p></div>
<div class="chips">{chips}</div>
<div class="area-cols">
<div><h3>Aircond Service Kuala Lumpur</h3><p>{kl} and all of KL.</p></div>
<div><h3>Aircond Service Selangor</h3><p>{sel} and nearby towns.</p></div></div>
<div class="area-note"><p data-area-text>Yes, we serve Kuala Lumpur. Same-day slots when available.</p>
<a class="btn btn-wa" data-area-link href="{wa('Hi QHC, I need aircond service in Kuala Lumpur. Is there a slot available?')}" target="_blank" rel="noopener">{ic("wa")}Book this area</a></div>
</div></div></section>"""

def review_cards(cls="review rv"):
    out = ""
    for i, (name, date, text, tr) in enumerate(REVIEWS):
        ini = "".join(w[0] for w in name.replace(".", "").split()[:2]).upper()
        trans = f'<p class="rv-tr"><span>Translation:</span> {tr}</p>' if tr else ""
        out += f"""<article class="{cls}"><div class="rv-who"><span class="rv-av" style="background:{AV_COLORS[i % len(AV_COLORS)]}">{ini}</span>
<div><b>{name}</b><small>Recommends QHC · {date}</small></div><span class="g" title="Facebook recommendation">{FB}</span></div>
<blockquote><p lang="{'ms' if tr else 'en'}">{text}</p></blockquote>{trans}</article>"""
    return out

def fb_badge(cls="gbadge rv d1"):
    return f'<a class="{cls}" href="{FB_REVIEWS}" target="_blank" rel="noopener">{FB}<div><b>Recommended on Facebook</b><small>See all reviews on our Facebook page</small></div></a>'

def sec_reviews():
    return f"""<section class="band soft" id="reviews"><div class="wrap">
<div class="rv-top"><div class="head rv"><span class="kicker">{ic("star")} Customer reviews</span><h2>What our customers say</h2><p>Real recommendations from homes and businesses across Kuala Lumpur and Selangor.</p></div>
{fb_badge()}</div>
<div class="rvcar rv" data-autoplay><div class="rvcar-track" aria-label="Customer reviews" tabindex="0">{review_cards("review rvcar-item")}</div>
<div class="car-nav"><button data-prev aria-label="Previous review">{ic("left")}</button><button data-next aria-label="Next review">{ic("right")}</button><a href="reviews.html">See all reviews →</a></div></div>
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
<div class="faq-aside rv"><div class="head"><span class="kicker">{ic("chat")} FAQ</span><h2>Aircond questions we hear every day</h2><p>Can't find your answer? Our team replies fast on WhatsApp.</p></div>
<div class="help"><b>Still have a question?</b><p>Send a photo of your unit and we'll tell you what it needs.</p><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}Ask on WhatsApp</a></div></div>
<div class="acc rv d1">{acc(FAQ_HOME)}<p style="margin-top:8px"><a href="faq.html" style="color:var(--sky);font-weight:700;text-decoration:none">See all FAQs →</a></p></div>
</div></section>"""

def contact_cards():
    return f"""<div class="cinfo">
<a class="ccard" href="tel:{PHONE_TEL}"><span class="ic">{ic("phone")}</span><span><small>Phone</small><b>{PHONE_DISPLAY}</b><span>Tap to call</span></span></a>
<a class="ccard wa" href="{wa()}" target="_blank" rel="noopener"><span class="ic">{ic("wa")}</span><span><small>WhatsApp</small><b>{PHONE_DISPLAY}</b><span>Fastest reply</span></span></a>
<a class="ccard" href="mailto:{EMAIL}"><span class="ic">{ic("mail")}</span><span><small>Email</small><b>{EMAIL}</b></span></a>
<a class="ccard" href="{FACEBOOK}" target="_blank" rel="noopener"><span class="ic fbi">{FB}</span><span><small>Facebook</small><b>QHC Aircond</b><span>Follow &amp; message us</span></span></a>
<div class="ccard wide"><span class="ic">{ic("clock")}</span><span><small>Business hours</small><b>{HOURS}</b></span></div>
<div class="ccard wide"><span class="ic">{ic("pin")}</span><span><small>Service areas</small><b>Kuala Lumpur &amp; Selangor</b><span>{", ".join(AREAS[2:])}</span></span></div>
<div class="ccard wide"><span class="ic">{ic("id")}</span><span><small>Registered business</small><b>{BIZ}</b><span>SSM: {SSM}</span></span></div>
</div>"""

def quote_form():
    opts = "".join(f"<option>{s[2]}</option>" for s in SERVICES) + "<option>Other</option>"
    areas = "".join(f"<option>{a}</option>" for a in AREAS) + "<option>Other area</option>"
    return f"""<form class="form" data-wa id="quote" novalidate>
<h2>Get a free quote</h2><p>Fill this in and it opens WhatsApp with your details ready to send.</p>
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
    wash_from = PRICES["Chemical Wash"][0][1]; inst_from = PRICES["Installation"][0][1]
    hero = f"""<section class="hero">
{hero_fx()}
<div class="hero-in"><div class="hero-copy">
<span class="pill"><span class="dot"></span>Same-day aircond service across KL &amp; Selangor</span>
<h1>Aircond Service in <em>Kuala Lumpur &amp; Selangor</em></h1>
<div class="sub"><strong>Chemical Wash from RM{wash_from} • Installation from RM{inst_from} • Repair • VRV/VRF</strong><span>Professional technicians • Clear prices • Homes, offices &amp; factories</span></div>
<div class="btns"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}WhatsApp Now</a><a class="btn btn-amber" href="pricing.html">View Pricing {ic("arrow")}</a></div>
<div class="hero-proof"><div class="avatars"><span style="background:#70C0E5">A</span><span style="background:#FBAB04">S</span><span style="background:#DCE9F8">K</span><span style="background:#9FE3B5">M</span></div>
<span><span class="stars">★★★★★</span><br>Recommended by customers on Facebook</span></div>
</div>
<figure class="hero-photo">{pic("job-outdoor-service", "QHC technician checking aircond gas pressure on a Daikin outdoor unit", "(min-width:1000px) 480px, 92vw", lazy=False)}
<figcaption class="hero-card"><b>Aircond not cold?</b><p>Send us a photo of your unit and your area. We reply with a price and the earliest slot.</p><a href="{wa('Hi QHC, my aircond is not cold. Can you check it?')}" target="_blank" rel="noopener">Get help on WhatsApp →</a></figcaption></figure>
</div>
</section>
<section class="trust" aria-label="Why customers trust QHC"><div class="trust-in rv">
<div class="trust-item big"><span class="ic">{ic("star")}</span><div><b>RM85</b><small>Chemical wash from</small></div></div>
<div class="trust-item"><span class="ic">{ic("tech")}</span><div><b>Professional Team</b><small>Trained aircond technicians</small></div></div>
<div class="trust-item"><span class="ic">{ic("fast")}</span><div><b>Same Day Service</b><small>When slots allow</small></div></div>
<div class="trust-item"><span class="ic">{ic("vrv")}</span><div><b>VRV / VRF Experts</b><small>Commercial systems</small></div></div>
<div class="trust-item"><span class="ic">{ic("id")}</span><div><b>SSM Registered</b><small>{SSM}</small></div></div>
</div></section>"""
    body = hero + promo_band() + sec_why() + sec_services() + sec_commercial() + sec_areas() + sec_gallery() + sec_reviews() + sec_faq() + sec_contact()
    return ("index.html", "Aircond Service Kuala Lumpur & Selangor | From RM85 | QHC",
            f"Aircond service in Kuala Lumpur & Selangor: chemical wash from RM{wash_from}, installation from RM{inst_from}, repair, gas top up and VRV/VRF service. WhatsApp +60 11-2119 4462.",
            body, [business_schema(), website_schema(), faq_schema(FAQ_HOME)])

def about():
    facts = f"""<div class="facts">
<div class="fact glass"><b>RM195</b><span>Installation from</span></div>
<div class="fact glass"><b><span data-count="16">16</span></b><span>Aircond services</span></div>
<div class="fact glass"><b>2</b><span>States covered: KL &amp; Selangor</span></div>
<div class="fact glass"><b>RM85</b><span>Chemical wash from</span></div></div>"""
    values = "".join(f'<li>{ic("checkc")}<span><b>{t}.</b> {d}</span></li>' for _, t, d in WHY[:6])
    body = page_hero("A dedicated aircond team for KL &amp; Selangor", "QHC Aircond Services Enterprise keeps homes and businesses across Kuala Lumpur and Selangor cool, clean and comfortable.", "About Us", "about.html")
    body += f"""<section class="band"><div class="wrap split">
<div class="media rv">{pic("job-chemical-wash", "QHC technician doing an aircond chemical wash in a bedroom in Kuala Lumpur", "(min-width:900px) 45vw, 92vw")}</div>
<div class="prose rv d1"><span class="kicker">{ic("id")} Who we are</span><h2>Air conditioning specialists, and nothing else</h2>
<p>{BIZ} (SSM {SSM}) is a Malaysian company that focuses on one thing: air conditioning. From a single bedroom unit to VRV and VRF systems in commercial buildings, aircond is all we do.</p>
<p>That focus means our technicians know the common faults of every major brand, carry the right parts and tools, and give you an honest price before any work starts.</p>
<ul class="ticks">{values}</ul></div></div></section>
<section class="band dark why"><div class="wrap"><div class="head rv"><span class="kicker">{ic("star")} QHC in numbers</span><h2>Growing through word of mouth</h2></div><div class="rv">{facts}</div></div></section>
<section class="band"><div class="wrap split rev">
<div class="media rv">{pic("job-office-cassette", "QHC technician servicing a ceiling cassette aircond in an open-plan office", "(min-width:900px) 45vw, 92vw")}</div>
<div class="prose rv d1"><span class="kicker">{ic("building")} Who we serve</span><h2>Residential and commercial clients</h2>
<p>We scale our team to the job, from a condo bedroom to multi-storey VRV / VRF systems.</p>
<ul class="ticks two"><li>{ic("check")}Homes &amp; condominiums</li><li>{ic("check")}Landed houses</li><li>{ic("check")}Offices</li><li>{ic("check")}Factories &amp; warehouses</li><li>{ic("check")}Hotels</li><li>{ic("check")}Schools</li><li>{ic("check")}Shops &amp; restaurants</li><li>{ic("check")}Property management</li></ul>
<div class="btns" style="margin-top:8px"><a class="btn btn-navy" href="aircond-services.html">Our services</a><a class="btn btn-line" href="pricing.html">Our prices</a></div></div></div></section>"""
    body += sec_process(soft=True) + cta_band()
    return ("about.html", "About QHC Aircond Services | Aircond Specialist KL & Selangor",
            f"QHC Aircond Services Enterprise (SSM {SSM}) is an aircond specialist serving homes and businesses in Kuala Lumpur & Selangor, from chemical wash to VRV/VRF.",
            body, [business_schema(), crumb_schema("about.html", "About Us")])

def detail(s):
    key, icon, title, text, grp, tag, price, bullets = s
    lis = "".join(f'<li>{ic("check")}{b}</li>' for b in bullets)
    pr = f' <a class="price-pill" href="pricing.html">{price}</a>' if price else ""
    return f"""<article class="detail rv" id="{key}"><div class="ic">{ic(icon)}</div><div>
<h3>{title}{pr}</h3><p>{text}</p><ul class="ticks two">{lis}</ul>
<div class="btns"><a class="btn btn-wa" href="{wa(f'Hi QHC, I would like a quote for {title}.')}" target="_blank" rel="noopener">{ic("wa")}Quote for {title.lower()}</a></div></div></article>"""

def aircond():
    signs = [("temp", "Not cooling like before", "Usually a dirty coil or low gas."), ("drop", "Water dripping indoors", "Blocked drain or dirty tray."),
             ("smell", "Musty or bad smell", "Mould growing on coil and blower."), ("noise", "Rattling or loud noise", "Loose parts or failing fan motor."),
             ("money", "Power bill going up", "A dirty unit works harder for less."), ("power", "Unit trips or won't start", "PCB, capacitor or sensor fault.")]
    sg = "".join(f'<div class="sign glass rv">{ic(i)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in signs)
    jump = "".join(f'<a class="chip" href="#{s[0]}">{s[2]}</a>' for s in SERVICES)
    body = page_hero("Aircond services in Kuala Lumpur &amp; Selangor", "Service, chemical wash, overhaul, installation, relocation, repair, gas top up and VRV/VRF maintenance for every major brand.", "Aircond Services", "aircond-services.html", ("pricing.html", "View Pricing"))
    body += promo_band()
    body += f'<section class="band"><div class="wrap"><div class="head rv"><span class="kicker">{ic("fan")} Home &amp; residential</span><h2>Aircond service, repair &amp; installation</h2><p>Every job ends with a test run in front of you.</p></div>'
    body += f'<nav class="chips jump rv" aria-label="Jump to a service">{jump}</nav>'
    body += f'<div class="grid" style="gap:18px">{"".join(detail(s) for s in SVC_HOME)}</div></div></section>'
    body += f'<section class="band dark why"><div class="wrap"><div class="head rv"><span class="kicker">{ic("warn")} Warning signs</span><h2>When to call us</h2><p>Any of these means your unit needs attention soon.</p></div><div class="signs">{sg}</div></div></section>'
    body += f'<section class="band soft" id="commercial"><div class="wrap"><div class="head rv"><span class="kicker">{ic("vrv")} Commercial &amp; VRV / VRF</span><h2>Commercial aircond maintenance</h2><p>VRV and VRF servicing plus planned maintenance for offices, factories, hotels and schools across KL &amp; Selangor.</p></div>'
    body += f'<div class="grid" style="gap:18px">{"".join(detail(s) for s in SVC_COMM)}</div></div></section>'
    body += f'<section class="band"><div class="wrap"><div class="head rv"><span class="kicker">{ic("spark")} Chemical wash</span><h2>Before and after</h2></div><div style="max-width:860px">{ba_slider()}</div></div></section>'
    body += cta_band("Book your aircond service today", "Tell us your unit brand, horsepower and quantity for a fast quotation.")
    return ("aircond-services.html", "Aircond Repair, Installation & VRV/VRF Service KL | QHC",
            "Aircond service, chemical wash, chemical overhaul, installation, relocation, repair, gas top up, water leakage repair and VRV/VRF service in Kuala Lumpur & Selangor.",
            body, [business_schema(), crumb_schema("aircond-services.html", "Aircond Services")])

def install_extras():
    free = "".join(f"<li>{ic('check')}<span>{t}</span></li>" for t in INSTALL_FREE)
    opt = "".join(f"<li>{ic('plus')}<span>{t}</span><b>RM{v}</b></li>" for t, v in INSTALL_OPTIONAL)
    return f"""<div class="pc-extras"><h3>FREE installation materials</h3><ul class="pc-free">{free}</ul>
<h3>Optional</h3><ul class="pc-opt">{opt}</ul></div>"""

def price_table(title, icon, rows, note, label, kicker, featured=False, extra="", from_line=None, book=None, suffix=None):
    suffix = suffix or {}
    trs = "".join(f'<tr><th scope="row">{k}</th><td><span class="rm">RM</span>{v}{suffix.get(k, "")}</td></tr>' for k, v in rows)
    return f"""<article class="pcard{' feat' if featured else ''} rv"><div class="pc-top"><div class="ic">{ic(icon)}</div><div><small>{kicker}</small><h2>{title}</h2></div></div>
{from_line or f'<p class="pc-from">From <b>RM{min(v for _, v in rows)}</b> per unit</p>'}
<table class="ptable"><caption class="sr">{title} prices</caption><thead><tr><th scope="col">{label}</th><th scope="col">Price</th></tr></thead><tbody>{trs}</tbody></table>
<p class="pc-note">{note}</p>{extra}
<a class="btn btn-wa" href="{wa(f'Hi QHC, I would like to book {(book or title).lower()}. Unit type / HP: ')}" target="_blank" rel="noopener">{ic("wa")}Book {(book or title).lower()}</a></article>"""

def repair_list():
    def price(v):
        if v.startswith("Quotation"):
            return f'<span class="rp-q">{v}</span>'
        m = re.match(r"(From )?RM(\d+)(.*)", v)
        fr, n, rest = m.group(1) or "", m.group(2), m.group(3)
        return f'<span class="rp-p">{"<small>From</small> " if fr else ""}<span class="rm">RM</span>{n}{f"<small>{rest.strip()}</small>" if rest.strip() else ""}</span>'
    cards = "".join(f"""<article class="rp-card rv d{i % 3}"><h3><span class="ic">{ic(icn)}</span><span><small>{i + 1}.</small> {t}</span></h3>
<ul>{"".join(f'<li><span>{k}</span>{price(v)}</li>' for k, v in rows)}</ul></article>""" for i, (icn, t, rows) in enumerate(REPAIRS))
    return f"""<section class="band" id="repair-prices"><div class="wrap">
<div class="head center rv"><span class="kicker">{ic("repair")} Repair price list</span><h2>Wall-Mounted Aircond – All HP</h2><p>Repair and troubleshooting prices per unit. Items marked Quotation Required are priced after checking, and you approve the price before any work.</p></div>
<div class="rp-grid">{cards}</div>
<div class="center-cta rv"><a class="btn btn-wa" href="{wa('Hi QHC, my wall-mounted aircond needs a repair. Problem: ')}" target="_blank" rel="noopener">{ic("wa")}WhatsApp for a repair quote</a></div>
</div></section>"""

def pricing():
    wash = price_table("Chemical Wash", "wash", PRICES["Chemical Wash"],
                       "Indoor to outdoor chemical wash, drainage and cooling checks, plus a FREE 20 PSI gas top-up. Additional gas RM1 per PSI. No hidden charges.", "Unit type", "Deep clean", True)
    wall_rows = [(f"Dismantling – {k}", v) for k, v in PRICES["Dismantling"]] + [(f"Installation – {k[:-2]} HP", v) for k, v in PRICES["Installation"]]
    inst = price_table("Wall-Mounted Aircond – All HP", "install", wall_rows,
                       "Installation includes a full test run. Longer piping or extra work is confirmed in your quotation.", "Service", "Dismantling &amp; installation",
                       extra=install_extras(), book="installation",
                       from_line=f'<p class="pc-from">Dismantling <b>RM{PRICES["Dismantling"][0][1]}</b>/unit · Installation from <b>RM{PRICES["Installation"][0][1]}</b></p>',
                       suffix={f"Dismantling – {k}": '<small class="per">/unit</small>' for k, _ in PRICES["Dismantling"]})
    others = "".join(f'<li><a href="aircond-services.html#{s[0]}">{ic(s[1])}<span>{s[2]}</span></a></li>' for s in SERVICES if not s[6])
    pfaq = [FAQ_HOME[0], FAQ_HOME[1], FAQ_MORE["Pricing & installation"][0], FAQ_MORE["Pricing & installation"][1]]
    body = page_hero("Aircond service prices in KL &amp; Selangor", "Simple, upfront pricing. Chemical wash from RM85 and installation from RM195 per unit.", "Pricing", "pricing.html")
    body += promo_band()
    body += f"""<section class="band soft"><div class="wrap">
<div class="head center rv"><span class="kicker">{ic("tag")} Price list</span><h2>Clear prices, no surprises</h2><p>All prices are per unit, in Ringgit Malaysia. You confirm the final quotation before we start.</p></div>
<div class="pgrid">{wash}{inst}</div>
<div class="pmore rv"><div><h3>Other aircond services</h3><p>Chemical overhaul, cassette units and commercial work depend on the unit, so we quote these after a quick look. WhatsApp a photo for a free quotation.</p>
<a class="btn btn-navy" href="{wa('Hi QHC, I would like a quotation. Service needed: ')}" target="_blank" rel="noopener">{ic("wa")}Get a free quotation</a></div>
<ul class="plist">{others}</ul></div>
</div></section>
{repair_list()}
<section class="band soft"><div class="wrap faq-wrap">
<div class="faq-aside rv"><div class="head"><span class="kicker">{ic("chat")} Pricing FAQ</span><h2>About our prices</h2><p>Need a price for several units? Send us the quantity and we will quote it on WhatsApp.</p></div></div>
<div class="acc rv d1">{acc(pfaq)}</div></div></section>"""
    body += cta_band("Book at these prices today", "WhatsApp your unit type and quantity. We reply with the earliest slot.")
    return ("pricing.html", "Aircond Chemical Wash & Installation Price KL | From RM85 | QHC",
            "Aircond chemical wash price in KL & Selangor: wall mounted RM85, cassette RM170. Aircond installation: 1.0HP & 1.5HP RM195, 2.0HP & 2.5HP RM250, 3.0HP RM280.",
            body, [business_schema(), crumb_schema("pricing.html", "Pricing"), faq_schema(pfaq)])

def gallery():
    filters = [("all", "All work"), ("wash", "Chemical wash"), ("overhaul", "Chemical overhaul"), ("install", "Installation"), ("commercial", "Commercial / VRV"), ("done", "Completed work")]
    fb = "".join(f'<button class="chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>' for k, t in filters)
    items = "".join(f'<figure class="gitem rv" data-cat="{cat}" role="button" tabindex="0">{badge(f)}{pic(f, t)}<figcaption>{t}<small>{c}</small></figcaption></figure>' for f, t, c, cat in GALLERY)
    body = page_hero("Our aircond work, before and after", "Chemical wash results, installations, VRV/VRF systems and completed jobs from across the Klang Valley.", "Gallery", "gallery.html")
    body += f'<section class="band soft"><div class="wrap gal">{ba_slider()}<div class="gal-side rv d1"><span class="kicker">{ic("spark")} Chemical wash</span><h2 class="h3">Drag to see the difference</h2><p>Dirt and mould build up on the coil over months of use. A chemical wash removes it, restoring airflow and cooling. From RM85 per wall-mounted unit.</p><a class="btn btn-wa" href="{wa("Hi QHC, I would like to book a chemical wash.")}" target="_blank" rel="noopener" style="width:max-content">{ic("wa")}Book a chemical wash</a></div></div></section>'
    body += f'<section class="band"><div class="wrap"><div class="head rv"><span class="kicker">{ic("install")} Projects</span><h2>Completed work</h2></div><div class="filters rv">{fb}</div><div class="gitems">{items}</div></div></section>'
    body += f'<div class="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><button aria-label="Close">{ic("x")}</button><figure><img src="" alt=""><figcaption></figcaption></figure></div>'
    body += cta_band()
    return ("gallery.html", "Aircond Chemical Wash Before & After | QHC KL & Selangor",
            "Before and after aircond chemical wash results, installations and VRV/VRF commercial projects by QHC Aircond in Kuala Lumpur & Selangor.",
            body, [business_schema(), crumb_schema("gallery.html", "Gallery")])

def reviews():
    body = page_hero("Customer reviews", "What homes and businesses across Kuala Lumpur and Selangor say about QHC.", "Reviews", "reviews.html")
    body += f"""<section class="band soft"><div class="wrap">
<div class="rv-sum rv">{FB.replace('<svg', '<svg style="width:56px;height:56px"')}
<div><div class="big" style="font-size:clamp(26px,3vw,34px)">Recommended on Facebook<small>{len(REVIEWS)} customers recommend QHC Aircond. Reviews are shown as written, with an English translation where needed.</small></div></div>
<div class="btns"><a class="btn btn-navy" href="{FB_REVIEWS}" target="_blank" rel="noopener">Read &amp; write reviews on Facebook</a><a class="btn btn-amber" href="{wa('Hi QHC, I would like to book a service.')}" target="_blank" rel="noopener">{ic("wa")}Book like they did</a></div></div>
<div class="grid g3 rv-grid">{review_cards()}</div>
</div></section>"""
    body += sec_process() + cta_band("Book your aircond service today", "WhatsApp us today for a free quotation.")
    return ("reviews.html", "Customer Reviews | QHC Aircond Service KL & Selangor",
            "Read customer reviews of QHC Aircond Services Enterprise, for aircond service, chemical wash and repair in KL & Selangor.",
            body, [business_schema(), crumb_schema("reviews.html", "Customer Reviews")])

def faq():
    all_items = list(FAQ_HOME)
    blocks = f'<h2 class="faq-cat">Popular questions</h2><div class="acc">{acc(FAQ_HOME)}</div>'
    for cat, items in FAQ_MORE.items():
        all_items += items
        blocks += f'<h2 class="faq-cat">{cat}</h2><div class="acc">{acc(items, False)}</div>'
    body = page_hero("Aircond service FAQ", "Prices, timing, warranty, VRV/VRF, brands and booking. Everything you need to know before you WhatsApp us.", "FAQ", "faq.html")
    body += f"""<section class="band"><div class="wrap faq-wrap">
<div class="faq-aside rv"><div class="help"><b>Didn't find your answer?</b><p>Send us a WhatsApp with a photo of your unit. We usually reply within minutes during business hours.</p>
<a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}Ask on WhatsApp</a><a class="btn btn-glass" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div>
<div class="rv d1" style="display:grid;gap:12px">{blocks}</div></div></section>"""
    body += cta_band()
    return ("faq.html", "Aircond FAQ: Chemical Wash & Installation Price KL | QHC",
            "Answers on aircond chemical wash price (RM85), installation price (from RM195), VRV/VRF service, warranty, same-day service and brands in Kuala Lumpur & Selangor.",
            body, [business_schema(), crumb_schema("faq.html", "FAQ"), faq_schema(all_items)])

def contact():
    body = page_hero("Contact QHC Aircond", "WhatsApp is the fastest way to reach us. Free quotation for every aircond job in KL &amp; Selangor.", "Contact", "contact.html")
    body += f"""<section class="band soft"><div class="wrap">
<div class="contact"><div class="rv">{contact_cards()}</div><div class="rv d1">{quote_form()}</div></div>
{mapbox()}</div></section>"""
    body += sec_areas() + cta_band()
    return ("contact.html", "Contact QHC Aircond | WhatsApp +60 11-2119 4462 | KL & Selangor",
            "Contact QHC Aircond Services for aircond service, chemical wash, installation and repair in Kuala Lumpur & Selangor. WhatsApp or call +60 11-2119 4462.",
            body, [business_schema(), crumb_schema("contact.html", "Contact")])

PAGES = (home, about, aircond, pricing, gallery, reviews, faq, contact)

def write_page(spec):
    fname, title, desc, body, schemas = spec
    html = head(title, desc, fname, schemas) + header(fname) + f'<main id="main">{body}</main>' + footer()
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)
    return fname

def extras():
    base = SITE_URL or "https://YOUR-DOMAIN"
    today = datetime.date.today().isoformat()
    pri = {"index.html": "1.0", "aircond-services.html": "0.9", "pricing.html": "0.9", "contact.html": "0.8"}
    urls = "".join(f"\n  <url><loc>{base}/{'' if h == 'index.html' else h}</loc><lastmod>{today}</lastmod><priority>{pri.get(h, '0.6')}</priority></url>" for h, _ in NAV)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}\n</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /_build/\n\nSitemap: {base}/sitemap.xml\n")

if __name__ == "__main__":
    pages = [write_page(p()) for p in PAGES]
    extras()
    print("built", pages)
