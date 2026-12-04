#!/usr/bin/env python3
"""Build previews/headers/: 50 structurally different header designs for the
Advitya locality pages, each in its own file (design-01.html ... design-50.html),
plus previews/headers/index.html, a numbered grid that loads every file in its
own frame at desktop or mobile width.

    python3 tools/build-header-previews.py        (run from the site root)

Preview only: nothing here touches the 50 locality pages. Pages are noindex.
Brand: navy, teal, white and light blue; the official logo; the verified
numbers (appointments +91 9211221552, WhatsApp +91 9211221551, 24x7
emergency +91 9211221553, info@advityahealthcares.com).
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "previews", "headers")
UP = "../../"

NAV = [("Home", "index.html", "fa-house", "Back to the start"),
       ("About Us", "advitya-healthcares.html", "fa-building-columns", "Who we are"),
       ("Treatments", "departments.html#treatments", "fa-stethoscope", "Surgery and care"),
       ("Doctors", "doctors.html", "fa-user-doctor", "Meet the specialists"),
       ("Facilities", "#facilities", "fa-hospital", "ICU, OT, labs"),
       ("Contact Us", "contact.html", "fa-envelope", "Reach the team")]


def href(u):
    return u if u.startswith("#") else UP + u


# ------------------------------------------------------------------ pieces
def logo(c=""):
    return (f'<a class="lg {c}" href="{UP}index.html" aria-label="Advitya Healthcares home">'
            f'<img src="{UP}images/advitya_logo_nav.png" alt="Advitya Healthcares"></a>')


def nav(c="", items=None, mode="text"):
    items = items if items is not None else NAV
    out = []
    for k, (n, u, ic, desc) in enumerate(items):
        if mode == "icon":
            inner = f'<i class="fa-solid {ic}" aria-hidden="true"></i><span>{n}</span>'
        elif mode == "desc":
            inner = f'<b>{n}</b><small>{desc}</small>'
        elif mode == "num":
            inner = f'<em>{NAV.index((n, u, ic, desc)) + 1:02d}</em>{n}'
        elif mode == "chev":
            inner = n + (' <i class="fa-solid fa-chevron-down cv" aria-hidden="true"></i>'
                         if n in ("About Us", "Treatments") else "")
        else:
            inner = n
        cur = ' aria-current="page"' if n == "Home" else ""
        out.append(f'<a href="{href(u)}"{cur}>{inner}</a>')
    return f'<nav class="nv {c}" aria-label="Main">' + "".join(out) + "</nav>"


def book(c="", label="Book Appointment", icon=True):
    i = '<i class="fa-regular fa-calendar-check" aria-hidden="true"></i>' if icon else ""
    return f'<a class="btn {c}" href="#appointment">{i}<span>{label}</span></a>'


def tel(c=""):
    return (f'<a class="tl {c}" href="tel:+919211221552"><i class="fa-solid fa-phone" aria-hidden="true"></i>'
            f'<span>+91 9211221552</span></a>')


def wa(c="", label="WhatsApp"):
    return (f'<a class="wa {c}" href="https://wa.me/919211221551" target="_blank" rel="noopener noreferrer">'
            f'<i class="fa-brands fa-whatsapp" aria-hidden="true"></i><span>{label}</span></a>')


def emg(c=""):
    return (f'<a class="em {c}" href="tel:+919211221553"><i class="fa-solid fa-truck-medical" aria-hidden="true"></i>'
            f'<span>24&times;7 Emergency <b>+91 9211221553</b></span></a>')


def mail(c=""):
    return (f'<a class="ml {c}" href="mailto:info@advityahealthcares.com"><i class="fa-regular fa-envelope" '
            f'aria-hidden="true"></i><span>info@advityahealthcares.com</span></a>')


def ic(kind, c=""):
    m = {"call": ("tel:+919211221552", "fa-solid fa-phone", "Call +91 9211221552", ""),
         "wa": ("https://wa.me/919211221551", "fa-brands fa-whatsapp", "WhatsApp +91 9211221551", " w"),
         "mail": ("mailto:info@advityahealthcares.com", "fa-regular fa-envelope", "Email", ""),
         "emg": ("tel:+919211221553", "fa-solid fa-truck-medical", "24x7 Emergency +91 9211221553", " e"),
         "pin": ("https://www.google.com/maps/dir/?api=1&amp;destination=22.3470699%2C88.4400202",
                 "fa-solid fa-location-dot", "Directions", ""),
         "search": ("#", "fa-solid fa-magnifying-glass", "Search", "")}[kind]
    return f'<a class="ic{m[3]} {c}" href="{m[0]}" aria-label="{m[2]}"><i class="{m[1]}" aria-hidden="true"></i></a>'


def blk(kind, c=""):
    m = {"call": ("tel:+919211221552", "fa-solid fa-phone", "Appointments", "+91 9211221552"),
         "wa": ("https://wa.me/919211221551", "fa-brands fa-whatsapp", "WhatsApp", "+91 9211221551"),
         "emg": ("tel:+919211221553", "fa-solid fa-truck-medical", "24&times;7 Emergency", "+91 9211221553"),
         "mail": ("mailto:info@advityahealthcares.com", "fa-regular fa-envelope", "Email", "info@advityahealthcares.com")}[kind]
    return (f'<a class="bk bk-{kind} {c}" href="{m[0]}"><i class="{m[1]}" aria-hidden="true"></i>'
            f'<span><small>{m[2]}</small><b>{m[3]}</b></span></a>')


def lang(c=""):
    return (f'<span class="lang {c}"><i class="fa-solid fa-globe" aria-hidden="true"></i> EN '
            f'<i class="fa-solid fa-chevron-down" aria-hidden="true"></i></span>')


def burger(c="", label=""):
    return (f'<button class="bg js-menu {c}" type="button" aria-label="Open menu">'
            f'<i class="fa-solid fa-bars" aria-hidden="true"></i>{label}</button>')


def search(c=""):
    return (f'<label class="sr {c}"><i class="fa-solid fa-magnifying-glass" aria-hidden="true"></i>'
            f'<input type="search" placeholder="Search doctors, treatments, facilities"></label>')


# mobile headers: eight different arrangements
def mob(kind):
    if kind == "A":
        return f'<div class="mb mA">{logo()}<span class="sp"></span>{ic("call")}{burger()}</div>'
    if kind == "B":
        return f'<div class="mb mB">{burger()}{logo()}{ic("call")}</div>'
    if kind == "C":
        return f'<div class="mb mC">{logo()}<span class="sp"></span>{book("sm", "Book")}{burger()}</div>'
    if kind == "D":
        return (f'<div class="mb mD"><div class="r1">{logo()}<span class="sp"></span>{burger()}</div>'
                f'<div class="r2">{tel("act")}{wa("act")}{book("act", "Book")}</div></div>')
    if kind == "E":
        return (f'<div class="mb mE"><a class="r0" href="tel:+919211221553"><i class="fa-solid fa-truck-medical" '
                f'aria-hidden="true"></i> 24&times;7 Emergency <b>+91 9211221553</b></a>'
                f'<div class="r1">{logo()}<span class="sp"></span>{burger()}</div></div>')
    if kind == "F":
        return (f'<div class="mb mF"><div class="r1">{logo()}<span class="sp"></span>{burger()}</div>'
                f'{nav("mnav", mode="icon")}</div>')
    if kind == "G":
        return f'<div class="mb mG">{logo("chip")}<span class="sp"></span>{ic("call", "lt")}{burger("lt")}</div>'
    if kind == "S":
        return (f'<div class="mb mS"><div class="r1">{logo()}<span class="sp"></span>{ic("call")}{burger()}</div>'
                f'{search()}</div>')
    raise ValueError(kind)


SP = '<span class="sp"></span>'
D = []


def design(name, about, mobile, html, css, body=""):
    D.append(dict(name=name, about=about, mobile=mobile, html=html, css=css, body=body))


N1, N2 = NAV[:3], NAV[3:]

# ============================================================ the 50 designs
design("Minimal White", "One slim white row: logo, menu pushed right, a quiet text-link CTA.", "A",
       f'<div class="dk wrap r">{logo()}{nav()}<a class="lnk" href="#appointment">Book appointment &rarr;</a></div>',
       """.d .r{display:flex;align-items:center;height:84px;gap:40px}.d .nv{margin-left:auto;gap:34px;font-weight:500}
.d .lnk{font:700 .95rem Outfit,sans-serif;color:var(--teal);border-bottom:2px solid var(--teal);padding-bottom:2px}
.d{border-bottom:1px solid var(--line)}""")

design("Two-Level Navigation", "Navy utility bar with contacts and hours above a white logo/menu/CTA bar.", "E",
       f'<div class="dk top"><div class="wrap tr">{tel()}{wa()}{emg()}{SP}<span><i class="fa-regular fa-clock"></i> OPD by appointment</span>{lang("dark")}</div></div>'
       f'<div class="dk wrap r">{logo()}{nav()}{book()}</div>',
       """.d .top{background:var(--navy);color:#fff;font-size:.82rem}.d .tr{display:flex;gap:26px;align-items:center;height:42px}
.d .tr i{color:#7FD6DD}.d .r{display:flex;align-items:center;height:86px;gap:30px}.d .nv{margin:0 auto}""")

design("Centred Logo, Balanced Menu", "Logo in the centre; three links either side; phone far left, CTA far right.", "B",
       f'<div class="dk wrap r">{tel()}{nav("a", N1)}{logo()}{nav("b", N2)}{book("pill")}</div>',
       """.d .r{display:grid;grid-template-columns:auto 1fr auto 1fr auto;align-items:center;gap:34px;height:104px}
.d .a{justify-content:flex-end}.d .lg img{height:64px}.d .tl{font:700 .9rem Outfit,sans-serif}.d .tl i{color:var(--teal)}
.d{border-bottom:1px solid var(--line)}""")

design("Split Navigation around CTA", "The appointment button sits in the middle of the menu; logo left, phone right.", "C",
       f'<div class="dk wrap r">{logo()}<div class="mid">{nav("", N1)}{book("pill")}{nav("", N2)}</div>{tel()}</div>',
       """.d .r{display:flex;align-items:center;height:90px;gap:24px}.d .mid{display:flex;align-items:center;gap:26px;margin:0 auto}
.d .tl{font:700 .9rem Outfit,sans-serif}.d .tl i{color:var(--teal)}""")

design("Floating Rounded Navigation", "The whole header floats as one white capsule over a light-blue page.", "A",
       f'<div class="dk cap">{logo()}{nav()}{ic("wa")}{book("pill")}</div>',
       """.d{background:transparent;padding:16px 24px 0}.d .cap{max-width:1200px;margin:0 auto;display:flex;align-items:center;gap:22px;
padding:10px 12px 10px 28px;background:#fff;border:1px solid var(--line);border-radius:999px;box-shadow:0 20px 40px -24px rgba(11,37,69,.45)}
.d .nv{margin:0 auto}.d .lg img{height:46px}.d .mb{background:#fff;border-radius:999px;margin:10px 12px 0}""", body="sky")

design("Premium Navy Contact Strip", "A tall navy strip with three labelled contact blocks and the CTA; clean white menu bar below.", "E",
       f'<div class="dk strip"><div class="wrap srow">{blk("call","dark")}{blk("wa","dark")}{blk("emg","dark")}{SP}{book()}</div></div>'
       f'<div class="dk wrap r">{logo()}{nav("ul")}</div>',
       """.d .strip{background:var(--navy)}.d .srow{display:flex;align-items:center;gap:34px;height:72px}
.d .r{display:flex;align-items:center;height:78px}.d .nv{margin-left:auto}""")

design("Left Logo, Centred Menu, Right CTA", "Three zones: logo, dotted menu in the exact centre, phone plus outline CTA.", "A",
       f'<div class="dk wrap r">{logo()}{nav("dots")}<div class="rt">{tel()}{book("line")}</div></div>',
       """.d .r{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:88px}.d .rt{display:flex;justify-content:flex-end;align-items:center;gap:18px}
.d .tl{font:700 .88rem Outfit,sans-serif}.d .tl i{color:var(--teal)}.d{box-shadow:0 10px 30px -20px rgba(11,37,69,.35)}""")

design("Compact Modern Navigation", "A short 60px bar: small logo, small menu, icon buttons, small CTA.", "C",
       f'<div class="dk wrap r">{logo()}{nav()}{SP}{ic("call")}{ic("wa")}{book("sm")}</div>',
       """.d .r{display:flex;align-items:center;height:60px;gap:12px}.d .lg img{height:38px}.d .nv{gap:22px;font-size:.84rem;margin-left:30px}
.d .ic{width:34px;height:34px}.d{border-bottom:1px solid var(--line)}""")

design("Elegant Border-Bottom", "Serif small-caps menu and a double rule beneath; appointments as an underlined word.", "B",
       f'<div class="dk wrap r">{logo()}{nav()}<a class="lnk" href="#appointment">Appointments</a>{lang()}</div>',
       """.d .r{display:flex;align-items:center;height:96px;gap:34px}.d .lg img{height:58px}
.d .nv{margin-left:auto;gap:30px;font:400 1rem Georgia,'Times New Roman',serif;font-variant:small-caps;letter-spacing:.06em}
.d .lnk{font:italic 1rem Georgia,serif;color:var(--teal);border-bottom:1px solid}.d{border-bottom:4px double var(--navy)}""")

design("Medical Corporate", "Logo left; on the right two stacked rows: contacts on top, menu and CTA below.", "E",
       f'<div class="dk wrap r">{logo()}<div class="col"><div class="r1">{tel()}{mail()}{emg()}{lang()}</div><div class="r2">{nav()}{book()}</div></div></div>',
       """.d .r{display:flex;align-items:center;gap:30px;padding-top:6px;padding-bottom:6px}.d .lg img{height:66px}.d .col{margin-left:auto}
.d .r1{display:flex;justify-content:flex-end;gap:22px;padding:8px 0;border-bottom:1px solid var(--line);font-size:.8rem}
.d .r1 i{color:var(--teal)}.d .r2{display:flex;align-items:center;justify-content:flex-end;gap:26px;padding:12px 0}""")

design("Vertical Side Rail", "A navy rail down the left edge with the logo, a vertical menu and the CTA at its foot.", "A",
       f'<div class="dk rail">{logo("chip")}{nav("", mode="icon")}<div class="foot">{book("full")}{tel("lt")}</div></div>',
       """body.rail-body{display:flex}.d{width:250px;flex:0 0 250px;min-height:100vh;background:var(--navy)}
.d .rail{display:flex;flex-direction:column;gap:22px;padding:22px 18px;height:100%}
.d .nv{flex-direction:column;align-items:stretch;gap:2px}.d .nv a{display:flex;gap:12px;align-items:center;padding:11px 12px;border-radius:10px;color:#fff}
.d .nv a i{color:#7FD6DD;width:18px}.d .nv a:hover,.d .nv a[aria-current]{background:rgba(255,255,255,.08);color:#fff}
.d .foot{margin-top:auto;display:grid;gap:10px}.demo{flex:1}
@media(max-width:1199px){body.rail-body{display:block}.d{width:auto;min-height:0;background:#fff}}""", body="rail-body")

design("Appointment Block", "A full-height teal block at the right end holds the CTA and phone line.", "C",
       f'<div class="dk r">{logo()}{nav()}<a class="blkcta" href="#appointment"><i class="fa-regular fa-calendar-check"></i><span><b>Book Appointment</b><small>or call +91 9211221552</small></span></a></div>',
       """.d .r{display:flex;align-items:stretch;height:92px;padding-left:max(32px,calc((100% - 1240px)/2 + 32px))}.d .lg,.d .nv{align-self:center}
.d .nv{margin-left:48px}.d .blkcta{margin-left:auto;display:flex;align-items:center;gap:14px;padding:0 36px;background:var(--teal);color:#fff}
.d .blkcta i{font-size:1.5rem}.d .blkcta b{display:block;font:700 1.02rem Outfit,sans-serif}.d .blkcta small{opacity:.85}
.d{border-bottom:1px solid var(--line)}""")

design("Contact Cards", "Logo with three bordered contact cards; a pill-shaped menu group and CTA on a second row.", "D",
       f'<div class="dk wrap r1">{logo()}{SP}{blk("call","card")}{blk("wa","card")}{blk("emg","card")}</div>'
       f'<div class="dk wrap r2">{nav("pills")}{book()}</div>',
       """.d .r1{display:flex;align-items:center;gap:14px;padding-top:16px;padding-bottom:12px}.d .lg img{height:60px}
.d .r2{display:flex;align-items:center;justify-content:space-between;padding-bottom:16px}""")

design("Segmented Menu", "The menu is a segmented control in the centre; CTA with a round icon on the right.", "A",
       f'<div class="dk wrap r">{logo()}{nav("seg")}<a class="rcta" href="#appointment"><span>Book Appointment</span><i class="fa-solid fa-arrow-right"></i></a></div>',
       """.d .r{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:88px}
.d .rcta{justify-self:end;display:inline-flex;align-items:center;gap:12px;font:700 .92rem Outfit,sans-serif;color:var(--navy)}
.d .rcta i{display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:var(--teal);color:#fff}""")

design("Icon Navigation", "Each menu item is an icon above its label; logo left, CTA right.", "F",
       f'<div class="dk wrap r">{logo()}{nav("icons", mode="icon")}{book()}</div>',
       """.d .r{display:flex;align-items:center;gap:30px;height:92px}.d .nv{margin-left:auto;gap:8px}
.d{border-bottom:1px solid var(--line)}""")

design("Descriptive Menu", "Menu items carry a one-line description and are divided by vertical rules.", "A",
       f'<div class="dk wrap r">{logo()}{nav("desc", mode="desc")}{book()}</div>',
       """.d .r{display:flex;align-items:center;gap:26px;height:96px}.d .nv{margin-left:auto;gap:0}
.d .nv a{display:flex;flex-direction:column;padding:4px 16px;border-left:1px solid var(--line)}.d .nv a:first-child{border-left:0}
.d .nv b{font:700 .9rem Outfit,sans-serif}.d .nv small{font:500 .72rem Inter,sans-serif;color:var(--body)}""")

design("Search-First", "A wide search bar beside the logo; menu and contacts on a second row.", "S",
       f'<div class="dk wrap r1">{logo()}{search()}{tel()}{book()}</div><div class="dk wrap r2">{nav()}{SP}{wa()}{emg()}</div>',
       """.d .r1{display:flex;align-items:center;gap:22px;padding-top:16px;padding-bottom:14px}.d .sr{flex:1;max-width:520px}
.d .tl{font:700 .9rem Outfit,sans-serif}.d .tl i,.d .wa i{color:var(--teal)}.d .r2{display:flex;align-items:center;gap:22px;height:52px;border-top:1px solid var(--line);font-size:.86rem}
.d{border-bottom:1px solid var(--line)}""")

design("Doctor-Focused", "A ‘Find a doctor’ selector joined to the Book button at the right of the bar.", "C",
       f'<div class="dk wrap r">{logo()}{nav()}<div class="find"><a class="fd" href="{UP}doctors.html"><i class="fa-solid fa-user-doctor"></i>Find a doctor<i class="fa-solid fa-chevron-down cv"></i></a>{book("join","Book")}</div></div>',
       """.d .r{display:flex;align-items:center;gap:30px;height:88px}.d .nv{margin-left:auto}
.d .find{display:flex;border:1.5px solid var(--line);border-radius:12px;overflow:hidden}
.d .fd{display:flex;align-items:center;gap:10px;padding:0 16px;font:600 .88rem Outfit,sans-serif}.d .fd i:first-child{color:var(--teal)}
.d .btn.join{border-radius:0}.d{box-shadow:0 8px 26px -20px rgba(11,37,69,.4)}""")

design("Appointment-Focused", "An inline booking strip (department, date, Book) sits under the main bar.", "C",
       f'<div class="dk wrap r1">{logo()}{nav()}{tel()}</div>'
       f'<div class="dk band"><div class="wrap r2"><b>Book an appointment</b><span class="sel"><i class="fa-solid fa-stethoscope"></i> Choose department <i class="fa-solid fa-chevron-down cv"></i></span><span class="sel"><i class="fa-regular fa-calendar"></i> Preferred date</span>{book("", "Book")}</div></div>',
       """.d .r1{display:flex;align-items:center;gap:30px;height:80px}.d .nv{margin-left:auto}.d .tl{font:700 .88rem Outfit,sans-serif}.d .tl i{color:var(--teal)}
.d .band{background:var(--sky)}.d .r2{display:flex;align-items:center;gap:14px;height:66px}.d .r2 b{font:700 .95rem Outfit,sans-serif;margin-right:auto}
.d .sel{display:flex;align-items:center;gap:10px;min-width:220px;height:44px;padding:0 14px;background:#fff;border:1px solid var(--line);border-radius:10px;font-size:.86rem;color:var(--body)}
.d .sel .cv{margin-left:auto}.d .sel i:first-child{color:var(--teal)}""")

design("Emergency-First", "A bold full-width emergency ribbon with a Call now button above the menu bar.", "E",
       f'<a class="dk rib" href="tel:+919211221553"><span class="wrap"><i class="fa-solid fa-truck-medical"></i><b>24&times;7 Emergency</b><span class="num">+91 9211221553</span><span class="now">Call now &rarr;</span></span></a>'
       f'<div class="dk wrap r">{logo()}{nav()}{book("line")}</div>',
       """.d .rib{display:block;background:var(--emg);color:#fff}.d .rib .wrap{display:flex;align-items:center;gap:16px;height:54px;font:600 .95rem Outfit,sans-serif}
.d .rib .num{font-size:1.25rem;font-weight:800}.d .rib .now{margin-left:auto;padding:7px 14px;border-radius:999px;background:#fff;color:var(--emg)}
.d .r{display:flex;align-items:center;gap:30px;height:84px}.d .nv{margin:0 auto}""")

design("Split Screen", "A navy panel holds the logo and the hospital name; the menu and CTA sit on white.", "A",
       f'<div class="dk r"><div class="lp">{logo("chip")}<span><b>Advitya Hospital Baruipur</b><small>Kulpi Road, Puratan Bazar</small></span></div><div class="rp">{nav()}{book()}</div></div>',
       """.d .r{display:flex;height:96px}.d .lp{flex:0 0 36%;display:flex;align-items:center;gap:16px;padding-left:max(32px,calc((100vw - 1240px)/2 + 32px));background:var(--navy);color:#fff}
.d .lp b{display:block;font:700 1rem Outfit,sans-serif}.d .lp small{opacity:.75;font-size:.8rem}.d .lp .lg img{height:48px}
.d .rp{flex:1;display:flex;align-items:center;gap:28px;padding:0 32px}.d .rp .nv{margin-left:auto}
@media(max-width:1240px){.d .lp span{display:none}.d .lp{flex:0 0 auto;padding-right:32px}.d .rp .nv{gap:20px}}""")

design("Angled Contact Panel", "A slanted navy-to-teal panel on the right carries the phone and CTA.", "B",
       f'<div class="dk r"><div class="wrap lft">{logo()}{nav()}</div><div class="ang">{tel("lt")}{book("white")}</div></div>',
       """.d .r{display:flex;height:90px}.d .lft{flex:1;display:flex;align-items:center;gap:40px;margin:0}.d .nv{margin-left:auto}
.d .ang{flex:0 0 420px;display:flex;align-items:center;justify-content:center;gap:20px;padding-left:56px;
background:linear-gradient(120deg,var(--navy),var(--teal));clip-path:polygon(14% 0,100% 0,100% 100%,0 100%)}
.d .tl{font:700 .9rem Outfit,sans-serif}""")

design("Transparent Overlay", "The header sits over the hospital photograph: white menu, logo on a white chip.", "G",
       f'<div class="dk wrap r">{logo("chip")}{nav("white")}{tel("lt")}{book("white")}</div>',
       """.d{position:absolute;top:0;left:0;right:0;background:linear-gradient(180deg,rgba(11,37,69,.75),rgba(11,37,69,0));z-index:2}
.d .r{display:flex;align-items:center;gap:28px;height:96px}.d .nv{margin-left:auto}.d .lg img{height:46px}.d .tl{font:700 .88rem Outfit,sans-serif}
.demo{height:340px;background:linear-gradient(90deg,rgba(11,37,69,.55),rgba(11,37,69,.1)),url(../../images/locality/advitya-hospital-baruipur.webp) 50% 20%/cover;color:#fff}""", body="overlay")

design("Floating Dock", "Logo centred on a light-blue band; the menu floats in a white dock over its bottom edge.", "B",
       f'<div class="dk band"><div class="wrap r">{tel()}{logo()}{book("pill")}</div><div class="dock">{nav()}</div></div>',
       """.d{background:transparent}.d .band{background:var(--sky);padding-bottom:0}.d .r{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:96px}
.d .r .btn{justify-self:end}.d .tl{font:700 .9rem Outfit,sans-serif}.d .tl i{color:var(--teal)}.d .lg img{height:62px}
.d .dock{position:relative;top:26px;width:max-content;margin:-4px auto 0;padding:14px 34px;background:#fff;border-radius:16px;box-shadow:0 20px 40px -24px rgba(11,37,69,.45)}
.demo{padding-top:40px}""")

design("Mirrored Layout", "Everything flips: CTA and phone on the left, menu in the middle, logo on the right.", "B",
       f'<div class="dk wrap r"><div class="lt">{book()}{tel()}</div>{nav()}{logo()}</div>',
       """.d .r{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:30px;height:90px}.d .lt{display:flex;align-items:center;gap:18px}
.d .lg{justify-self:end}.d .nv{gap:24px}.d .tl{font:700 .88rem Outfit,sans-serif}.d .tl i{color:var(--teal)}.d{border-bottom:1px solid var(--line)}""")

design("Numbered Editorial", "Menu items numbered 01–06 like a magazine contents line; CTA as an arrow link.", "A",
       f'<div class="dk wrap r">{logo()}{nav("num", mode="num")}<a class="lnk" href="#appointment">Book an appointment <i class="fa-solid fa-arrow-up-right-from-square"></i></a></div>',
       """.d .r{display:flex;align-items:center;gap:40px;height:96px}.d .nv{margin-left:auto;gap:30px;font-weight:500}
.d .nv em{font:700 .66rem Inter,sans-serif;color:var(--teal);margin-right:6px;vertical-align:super;font-style:normal}
.d .lnk{font:700 .9rem Outfit,sans-serif;color:var(--navy);padding:10px 0;border-bottom:2px solid var(--teal)}.d{border-bottom:1px solid var(--navy)}""")

design("Grid Cells", "The bar is a ruled grid: a logo cell, one equal cell per menu item, a filled CTA cell.", "A",
       f'<div class="dk r">{logo()}{nav("cells")}<a class="cta" href="#appointment"><i class="fa-regular fa-calendar-check"></i> Book Appointment</a></div>',
       """.d .r{display:flex;align-items:stretch;height:84px;border-bottom:1px solid var(--line)}.d .lg{display:flex;align-items:center;padding:0 32px;border-right:1px solid var(--line)}
.d .nv{flex:1;gap:0;align-items:stretch}.d .nv a{flex:1;display:flex;align-items:center;justify-content:center;border-right:1px solid var(--line)}
.d .nv a:hover{background:var(--sky)}.d .cta{display:flex;align-items:center;gap:10px;padding:0 32px;background:var(--teal);color:#fff;font:700 .92rem Outfit,sans-serif}""")

design("Badge Logo", "A slim navy bar; the logo sits in a white circular badge hanging below its centre.", "B",
       f'<div class="dk bar"><div class="wrap r">{nav("white", N1)}<span class="gap"><span class="badge">{logo()}</span></span>{nav("white", N2)}</div></div>'
       f'<a class="dk cta" href="#appointment"><i class="fa-regular fa-calendar-check"></i> Book Appointment</a>',
       """.d{background:transparent}.d .bar{background:var(--navy)}.d .r{display:grid;grid-template-columns:1fr 190px 1fr;align-items:center;height:64px;gap:28px}
.d .nv{gap:30px}.d .nv:first-child{justify-content:flex-end}.d .nv:last-child{justify-content:flex-start}
.d .gap{position:relative;height:64px}.d .badge{position:absolute;left:50%;top:6px;transform:translateX(-50%);width:150px;height:150px;border-radius:50%;
background:#fff;display:grid;place-items:center;box-shadow:0 18px 34px -18px rgba(11,37,69,.5);border:4px solid var(--teal)}.d .badge img{height:72px}
.d .cta{position:absolute;right:32px;top:76px;display:inline-flex;align-items:center;gap:9px;padding:11px 18px;border-radius:999px;background:var(--teal);color:#fff;
font:700 .86rem Outfit,sans-serif;box-shadow:0 14px 26px -14px rgba(14,154,167,.8)}.demo{padding-top:90px}""")

design("Joined Action Group", "Call, WhatsApp and Book joined into one segmented button group on the right.", "D",
       f'<div class="dk wrap r">{logo()}{nav("small")}<div class="grp">{tel()}{wa()}{book("join")}</div></div>',
       """.d .r{display:flex;align-items:center;gap:30px;height:84px}.d .nv{margin:0 auto;gap:22px;font-size:.86rem}
.d .grp{display:flex;align-items:stretch;height:46px;border:1.5px solid var(--line);border-radius:12px;overflow:hidden}
.d .grp>a{display:flex;align-items:center;gap:8px;padding:0 14px;font:600 .84rem Outfit,sans-serif;border-right:1.5px solid var(--line)}
.d .grp .wa i{color:#1FA855}.d .grp .tl i{color:var(--teal)}.d .grp .btn{border-radius:0;border:0;min-height:0}""")

design("Facts Row", "A static row of four hospital facts with dividers sits above the main bar.", "A",
       f'<div class="dk facts"><div class="wrap fr"><span><i class="fa-solid fa-truck-medical"></i> Emergency 24&times;7</span><span><i class="fa-solid fa-heart-pulse"></i> ICU + Neonatal ICU</span><span><i class="fa-solid fa-location-dot"></i> Kulpi Road, Baruipur</span><span><i class="fa-regular fa-calendar"></i> OPD by appointment</span></div></div>'
       f'<div class="dk wrap r">{logo()}{nav()}{book()}</div>',
       """.d .facts{background:var(--sky)}.d .fr{display:flex;justify-content:space-between;height:44px;align-items:center;font-size:.82rem;font-weight:600}
.d .fr span+span{border-left:1px solid var(--sky2);padding-left:30px}.d .fr i{color:var(--teal);margin-right:6px}
.d .r{display:flex;align-items:center;gap:30px;height:84px}.d .nv{margin-left:auto}""")

design("Address-First", "The hospital address and a directions link lead; the menu runs centred on a second row.", "A",
       f'<div class="dk wrap r1">{logo()}<span class="addr"><i class="fa-solid fa-location-dot"></i><span><b>Advitya Hospital Baruipur</b>Kulpi Road, Puratan Bazar, Subuddhipur, Baruipur &ndash; 700144</span></span><a class="dir" href="https://www.google.com/maps/dir/?api=1&amp;destination=22.3470699%2C88.4400202">Get directions &rarr;</a>{book()}</div>'
       f'<div class="dk wrap r2">{nav()}</div>',
       """.d .r1{display:flex;align-items:center;gap:26px;height:88px}.d .addr{display:flex;gap:12px;align-items:center;margin-left:20px;font-size:.84rem;color:var(--body)}
.d .addr>i{display:grid;place-items:center;width:38px;height:38px;border-radius:12px;background:var(--sky);color:var(--teal)}.d .addr b{display:block;color:var(--navy);font-family:Outfit,sans-serif}
.d .dir{margin-left:auto;font:700 .88rem Outfit,sans-serif;color:var(--teal)}.d .r2{display:flex;justify-content:center;height:52px;align-items:center;border-top:1px solid var(--line)}
.d .r2 .nv{gap:46px}.d{border-bottom:1px solid var(--line)}""")

design("Logo with Hospital Name", "The logo is followed by a divider and the hospital’s name as text; menu right.", "A",
       f'<div class="dk wrap r">{logo()}<span class="vr"></span><span class="nm"><b>Advitya Hospital Baruipur</b><small>A unit of Advitya Healthcares Pvt Ltd</small></span>{nav()}{book()}</div>',
       """.d .r{display:flex;align-items:center;gap:20px;height:88px}.d .vr{width:1px;height:44px;background:var(--line)}
.d .nm b{display:block;font:700 1.02rem Outfit,sans-serif}.d .nm small{font-size:.74rem;color:var(--body)}.d .nv{margin-left:auto;gap:24px}
.d{border-bottom:1px solid var(--line)}""")

design("Card Header", "The header is an inset white card with two internal rows: contacts and menu.", "A",
       f'<div class="dk card"><div class="r1">{logo()}{SP}{blk("call")}{blk("emg")}{book()}</div><div class="r2">{nav()}</div></div>',
       """.d{background:transparent;padding:14px 24px 0}.d .card{max-width:1220px;margin:0 auto;background:#fff;border-radius:22px;box-shadow:0 24px 50px -30px rgba(11,37,69,.45);border:1px solid var(--line)}
.d .r1{display:flex;align-items:center;gap:26px;padding:14px 26px}.d .r2{display:flex;justify-content:center;padding:12px 26px;border-top:1px solid var(--line)}.d .r2 .nv{gap:44px}
.d .mb{background:#fff;border-radius:18px;margin:10px 12px 0}""", body="sky")

design("Hotline with Tab Row", "A big hotline number beside the logo; a full-width tab row with a tab-shaped CTA at its end.", "E",
       f'<div class="dk wrap r1">{logo()}<a class="hot" href="tel:+919211221553"><small>Call us 24&times;7</small><b>+91 9211221553</b></a></div>'
       f'<div class="dk wrap r2">{nav("tabs")}<a class="tabcta" href="#appointment"><i class="fa-regular fa-calendar-check"></i> Book Appointment</a></div>',
       """.d .r1{display:flex;align-items:center;justify-content:space-between;height:90px}.d .lg img{height:66px}
.d .hot{text-align:right}.d .hot small{display:block;font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:var(--teal);font-weight:700}
.d .hot b{font:800 1.7rem Outfit,sans-serif}.d .r2{display:flex;align-items:flex-end;border-bottom:3px solid var(--navy)}
.d .nv.tabs{flex:1;gap:0}.d .nv.tabs a{flex:1;text-align:center;padding:14px 0;border-bottom:3px solid transparent;margin-bottom:-3px}
.d .nv.tabs a:hover,.d .nv.tabs a[aria-current]{border-color:var(--teal)}
.d .tabcta{display:flex;align-items:center;gap:10px;padding:14px 26px;background:var(--navy);color:#fff;border-radius:12px 12px 0 0;font:700 .9rem Outfit,sans-serif}""")

design("Vertical Dividers", "Logo, menu, stacked contacts and CTA each in their own column, split by full-height rules.", "A",
       f'<div class="dk wrap r"><div class="c">{logo()}</div><div class="c grow">{nav()}</div><div class="c stk">{tel()}{wa()}</div><div class="c">{book()}</div></div>',
       """.d .r{display:flex;align-items:stretch;height:92px}.d .c{display:flex;align-items:center;padding:0 26px;border-left:1px solid var(--line)}
.d .c:first-child{border-left:0;padding-left:0}.d .c:last-child{padding-right:0}.d .grow{flex:1;justify-content:center}
.d .stk{flex-direction:column;align-items:flex-start;justify-content:center;gap:4px;font-size:.84rem}.d .stk i{color:var(--teal);width:16px}
.d{border-bottom:1px solid var(--line)}""")

design("App-Style Bar", "A ‘Menu’ button and search on the left, logo centred, call and Book on the right.", "B",
       f'<div class="dk wrap r"><div class="lt">{burger("txt", " Menu")}{ic("search")}</div>{logo()}<div class="rt">{ic("call")}{book()}</div></div>',
       """.d .r{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:86px}.d .lt{display:flex;gap:12px;align-items:center}
.d .rt{display:flex;gap:12px;align-items:center;justify-content:flex-end}.d .lg img{height:58px}
.d .bg.txt{display:inline-flex;gap:10px;width:auto;padding:0 18px;font:700 .9rem Outfit,sans-serif}.d{border-bottom:1px solid var(--line)}""")

design("Utility Rail", "A narrow navy column at the far right stacks call, WhatsApp and email icons.", "A",
       f'<div class="dk r"><div class="wrap in">{logo()}{nav()}{book()}</div><div class="rail">{ic("call","lt")}{ic("wa","lt")}{ic("mail","lt")}</div></div>',
       """.d .r{display:flex;align-items:stretch}.d .in{flex:1;display:flex;align-items:center;gap:30px;height:120px;margin:0}.d .nv{margin-left:auto}
.d .rail{flex:0 0 60px;display:flex;flex-direction:column;justify-content:center;gap:4px;align-items:center;background:var(--navy)}
.d .rail .ic{width:34px;height:34px;border:0}.d .lg img{height:62px}""")

design("Teal Gradient Banner", "A navy-to-teal gradient band: logo chip left; menu above a line of facts in the centre; white CTA right.", "G",
       f'<div class="dk wrap r">{logo("chip")}<div class="mid">{nav("white")}<p class="facts"><span><i class="fa-solid fa-truck-medical"></i> Emergency 24&times;7: +91 9211221553</span><span><i class="fa-solid fa-heart-pulse"></i> ICU + Neonatal ICU</span><span><i class="fa-solid fa-location-dot"></i> Kulpi Road, Baruipur</span></p></div>{book("white")}</div>',
       """.d{background:linear-gradient(110deg,var(--navy) 0%,var(--teal) 100%)}.d .r{display:flex;align-items:center;gap:34px;height:108px}
.d .mid{flex:1;display:flex;flex-direction:column;align-items:center;gap:10px}.d .facts{display:flex;gap:26px;margin:0;font-size:.78rem;color:rgba(255,255,255,.8)}
.d .facts i{color:#9FE3E8;margin-right:5px}.d .facts span+span{padding-left:26px;border-left:1px solid rgba(255,255,255,.25)}.d .lg img{height:48px}""")

design("Light-Blue Chips", "A light-blue bar where each menu item is a white rounded chip.", "A",
       f'<div class="dk wrap r">{logo()}{nav("chips")}{book("navy")}</div>',
       """.d{background:var(--sky)}.d .r{display:flex;align-items:center;gap:26px;height:88px}.d .nv{margin-left:auto;gap:8px}""")

design("Two-Tone Bar", "A white logo box on the left; the rest of the bar is navy with a white menu.", "G",
       f'<div class="dk r"><div class="box">{logo()}</div><div class="navy">{nav("white")}{tel("lt")}{book()}</div></div>',
       """.d .r{display:flex;height:88px}.d .box{display:flex;align-items:center;padding:0 40px 0 max(32px,calc((100vw - 1240px)/2 + 32px));background:#fff;
clip-path:polygon(0 0,100% 0,90% 100%,0 100%)}.d .navy{flex:1;display:flex;align-items:center;gap:26px;padding:0 32px 0 20px;background:var(--navy);margin-left:-30px}
.d .navy .nv{margin:0 auto}.d .tl{font:700 .86rem Outfit,sans-serif}.d{background:var(--navy)}""")

design("Info Strip Below", "Main bar first; a light-blue information strip runs underneath it.", "A",
       f'<div class="dk wrap r">{logo()}{nav()}{book()}</div><div class="dk strip"><div class="wrap srow"><span><i class="fa-regular fa-clock"></i> OPD by appointment</span>{emg()}<span><i class="fa-solid fa-location-dot"></i> Kulpi Road, Puratan Bazar, Baruipur</span></div></div>',
       """.d .r{display:flex;align-items:center;gap:30px;height:86px}.d .nv{margin-left:auto}.d .strip{background:var(--sky);border-top:1px solid var(--sky2)}
.d .srow{display:flex;justify-content:space-between;align-items:center;height:42px;font-size:.82rem}.d .srow i{color:var(--teal);margin-right:6px}""")

design("Tagline and Stacked Menu", "Logo with a large tagline on the left; the menu in two rows of three beside the CTA.", "A",
       f'<div class="dk wrap r">{logo()}<p class="tag">Specialist surgery and critical care in Baruipur</p>{nav("grid3")}{book()}</div>',
       """.d .r{display:flex;align-items:center;gap:28px;height:120px}.d .tag{max-width:250px;margin:0;font:700 1.15rem Outfit,sans-serif;line-height:1.25;color:var(--navy);
padding-left:26px;border-left:3px solid var(--teal)}.d .nv.grid3{margin-left:auto;display:grid;grid-template-columns:repeat(3,auto);gap:8px 30px}
.d{border-bottom:1px solid var(--line)}""")

design("Stacked Numbers", "Two phone lines stacked on the right with labels, then a square Book tile.", "C",
       f'<div class="dk wrap r">{logo()}{nav()}<div class="stack"><a href="tel:+919211221552"><small>Appointments</small>+91 9211221552</a><a href="tel:+919211221553"><small>Emergency 24&times;7</small>+91 9211221553</a></div><a class="sq" href="#appointment"><i class="fa-regular fa-calendar-check"></i><span>Book</span></a></div>',
       """.d .r{display:flex;align-items:center;gap:26px;height:96px}.d .nv{margin:0 auto}.d .stack{display:grid;font:700 .9rem Outfit,sans-serif}
.d .stack a{padding:4px 0}.d .stack a+a{border-top:1px solid var(--line)}.d .stack small{display:inline-block;width:130px;font:600 .7rem Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--teal)}
.d .sq{display:grid;place-items:center;gap:2px;width:66px;height:66px;border-radius:14px;background:var(--teal);color:#fff;font:700 .78rem Outfit,sans-serif}.d .sq i{font-size:1.2rem}""")

design("Luxury Centred", "A large centred logo with address and CTA in the corners; a wide-spaced uppercase menu below.", "B",
       f'<div class="dk wrap r1"><span class="addr"><i class="fa-solid fa-location-dot"></i> Kulpi Road, Baruipur</span>{logo()}<span class="rt"><a class="lnk" href="#appointment">Book appointment</a>{lang()}</span></div><div class="dk wrap r2">{nav("caps")}</div>',
       """.d .r1{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:110px}.d .lg img{height:74px}
.d .addr{font-size:.82rem;color:var(--body)}.d .addr i{color:var(--teal)}.d .rt{display:flex;justify-content:flex-end;align-items:center;gap:18px}
.d .lnk{font:600 .9rem Georgia,serif;font-style:italic;color:var(--navy);border-bottom:1px solid var(--teal)}
.d .r2{display:flex;justify-content:center;height:54px;align-items:center;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.d .nv.caps{gap:52px;font:600 .74rem Inter,sans-serif;letter-spacing:.22em;text-transform:uppercase}""")

design("Side Tab CTA", "A simple bar plus a vertical ‘Book Appointment’ tab hanging at the right edge.", "C",
       f'<div class="dk wrap r">{logo()}{nav()}{tel()}</div><a class="dk vtab" href="#appointment">Book Appointment</a>',
       """.d .r{display:flex;align-items:center;gap:34px;height:86px}.d .nv{margin-left:auto}.d .tl{font:700 .9rem Outfit,sans-serif}.d .tl i{color:var(--teal)}
.d .vtab{position:absolute;right:0;top:100%;writing-mode:vertical-rl;transform:rotate(180deg);padding:20px 12px;background:var(--teal);color:#fff;
font:700 .86rem Outfit,sans-serif;letter-spacing:.06em;border-radius:0 12px 12px 0}.d{border-bottom:1px solid var(--line)}""")

design("Dual CTA", "Two calls to action side by side: Book Appointment and WhatsApp consult.", "D",
       f'<div class="dk wrap r">{logo()}{nav()}{book()}{wa("wbtn", "WhatsApp us")}</div>',
       """.d .r{display:flex;align-items:center;gap:14px;height:88px}.d .nv{margin:0 auto}
.d .wbtn{display:inline-flex;align-items:center;gap:8px;min-height:46px;padding:0 18px;border:1.5px solid #1FA855;border-radius:10px;color:#1FA855;font:700 .88rem Outfit,sans-serif}""")

design("Overlapping Navy Menu Bar", "Logo and contact blocks on white; a rounded navy menu bar overlaps the edge below.", "E",
       f'<div class="dk wrap r1">{logo()}{SP}{blk("call")}{blk("emg")}</div><div class="dk wrap"><div class="bar">{nav("white")}{book()}</div></div>',
       """.d{background:transparent}.d .r1{display:flex;align-items:center;gap:30px;height:96px;background:#fff}.d .lg img{height:62px}
.d .bar{position:relative;top:28px;margin-top:-28px;display:flex;align-items:center;justify-content:space-between;padding:10px 12px 10px 30px;background:var(--navy);
border-radius:16px;box-shadow:0 20px 40px -22px rgba(11,37,69,.6)}.demo{padding-top:40px}""", body="whitehead")

design("Mega Menu", "Menu items with chevrons open a three-column panel (shown open) of services.", "A",
       f'<div class="dk wrap r">{logo()}{nav("", mode="chev")}{book()}</div>'
       f'<div class="dk mega"><div class="wrap mg"><div><h4>Surgery</h4><a>General and laparoscopic surgery</a><a>GI, liver and pancreatic surgery</a><a>GI cancer surgery</a><a>Urology and andrology</a></div>'
       f'<div><h4>Critical care</h4><a>ICU with ventilator support</a><a>Neonatal ICU</a><a>Trauma surgery and critical care</a></div>'
       f'<div><h4>Diagnostics</h4><a>Endoscopy, colonoscopy, ERCP</a><a>Labs, X-ray and ECG</a></div>'
       f'<a class="feat" href="tel:+919211221553"><small>24&times;7 Emergency</small><b>+91 9211221553</b><span>Call now &rarr;</span></a></div></div>',
       """.d .r{display:flex;align-items:center;gap:30px;height:84px}.d .nv{margin-left:auto}.d .cv{font-size:.6rem;color:var(--teal)}
.d .mega{border-top:1px solid var(--line);background:#fff;box-shadow:0 30px 50px -30px rgba(11,37,69,.4)}.d .mg{display:grid;grid-template-columns:repeat(3,1fr) 1.1fr;gap:30px;padding-top:22px;padding-bottom:24px}
.d .mg h4{margin:0 0 10px;font:700 .72rem Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--teal)}.d .mg div a{display:block;padding:5px 0;font-size:.88rem}
.d .feat{padding:20px;border-radius:16px;background:var(--sky)}.d .feat small{display:block;font-weight:700;color:var(--teal)}.d .feat b{display:block;font:800 1.3rem Outfit,sans-serif;margin:4px 0 8px}
.d .feat span{font-weight:700;font-size:.86rem}""")

design("Three Floating Pills", "Logo, menu and CTA float as three separate white and teal capsules.", "A",
       f'<div class="dk pills"><div class="p">{logo()}</div><div class="p">{nav()}</div><a class="p cta" href="#appointment"><i class="fa-regular fa-calendar-check"></i> Book Appointment</a></div>',
       """.d{background:transparent;padding:18px 24px 0}.d .pills{max-width:1220px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:14px}
.d .p{display:flex;align-items:center;height:62px;padding:0 24px;background:#fff;border-radius:999px;box-shadow:0 16px 34px -22px rgba(11,37,69,.45)}
.d .lg img{height:42px}.d .cta{gap:10px;background:var(--teal);color:#fff;font:700 .92rem Outfit,sans-serif}
.d .mb{background:#fff;border-radius:999px;margin:10px 12px 0}""", body="sky")

design("International Three-Tier", "Utility row, brand row with search and CTA, and a centred navy menu row.", "E",
       f'<div class="dk t1"><div class="wrap r">{mail()}{wa()}{emg()}{SP}{lang()}</div></div>'
       f'<div class="dk wrap t2">{logo()}{search()}{blk("call")}{book()}</div>'
       f'<div class="dk t3"><div class="wrap">{nav("white caps2")}</div></div>',
       """.d .t1{background:#F4F7FA;border-bottom:1px solid var(--line)}.d .t1 .r{display:flex;align-items:center;gap:24px;height:38px;font-size:.78rem}.d .t1 i{color:var(--teal)}
.d .t1 .lang{background:#fff}.d .t2{display:flex;align-items:center;gap:24px;height:88px}.d .sr{flex:1;max-width:460px;margin:0 auto}
.d .t3{background:var(--navy)}.d .t3 .nv{justify-content:center;gap:48px;height:50px;font:600 .8rem Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase}""")

assert len(D) == 50, len(D)

# ------------------------------------------------------------------- base css
BASE = r"""
:root{--navy:#0B2545;--navy2:#13315C;--teal:#0E9AA7;--teal2:#0B7C86;--sky:#E6F3FB;--sky2:#CFE8F6;--line:#E1E8F0;--body:#4A5A6E;--emg:#C0392B}
*{box-sizing:border-box}html,body{margin:0}body{font-family:Inter,system-ui,sans-serif;color:var(--navy);background:#fff}
body.sky,body.whitehead{background:var(--sky)}a{color:inherit;text-decoration:none}
.d{position:relative;background:#fff;z-index:2}.wrap{max-width:1240px;margin:0 auto;padding:0 32px}.sp{flex:1}
.lg{display:inline-flex;align-items:center;flex:0 0 auto}.lg img{height:54px;width:auto;display:block}
.lg.chip{background:#fff;border-radius:14px;padding:6px 12px}
.nv{display:flex;align-items:center;gap:28px;font:600 .93rem Outfit,sans-serif;white-space:nowrap}
.nv a{position:relative;color:var(--navy);transition:color .2s,background .2s}.nv a:hover{color:var(--teal)}
.nv a[aria-current]{color:var(--teal)}
.nv.white a{color:#fff}.nv.white a:hover,.nv.white a[aria-current]{color:#9FE3E8}
.nv.ul a{padding:28px 0}.nv.ul a::after{content:"";position:absolute;left:0;right:0;bottom:18px;height:3px;border-radius:3px;background:var(--teal);transform:scaleX(0);transition:transform .25s}
.nv.ul a:hover::after,.nv.ul a[aria-current]::after{transform:scaleX(1)}
.nv.dots a+a::before{content:"";position:absolute;left:-16px;top:50%;width:4px;height:4px;margin-top:-2px;border-radius:50%;background:var(--sky2)}
.nv.pills{gap:4px;padding:5px;background:var(--sky);border-radius:999px}.nv.pills a{padding:9px 18px;border-radius:999px}.nv.pills a:hover,.nv.pills a[aria-current]{background:#fff;color:var(--navy)}
.nv.seg{gap:0;padding:4px;border:1.5px solid var(--line);border-radius:999px}.nv.seg a{padding:9px 18px;border-radius:999px}
.nv.seg a[aria-current]{background:var(--navy);color:#fff}.nv.seg a:hover{background:var(--sky);color:var(--navy)}
.nv.icons a{display:flex;flex-direction:column;align-items:center;gap:5px;padding:8px 12px;border-radius:12px;font-size:.8rem}.nv.icons a i{font-size:1.15rem;color:var(--teal)}
.nv.icons a:hover{background:var(--sky)}
.nv.chips a{padding:10px 18px;border-radius:999px;background:#fff;box-shadow:0 6px 16px -10px rgba(11,37,69,.35)}.nv.chips a[aria-current]{background:var(--navy);color:#fff}
.btn{display:inline-flex;align-items:center;gap:9px;min-height:46px;padding:0 22px;border-radius:10px;background:var(--teal);color:#fff;font:700 .9rem Outfit,sans-serif;white-space:nowrap;border:2px solid transparent;transition:background .2s,transform .2s,color .2s}
.btn:hover{background:var(--teal2);transform:translateY(-1px)}.btn.pill{border-radius:999px}.btn.sm{min-height:36px;padding:0 14px;font-size:.82rem;border-radius:8px}
.btn.line{background:transparent;border-color:var(--teal);color:var(--teal)}.btn.line:hover{background:var(--teal);color:#fff}
.btn.white{background:#fff;color:var(--navy)}.btn.white:hover{background:var(--sky)}.btn.navy{background:var(--navy)}.btn.full{justify-content:center}
.tl,.wa,.em,.ml{display:inline-flex;align-items:center;gap:8px;white-space:nowrap}.wa i{color:#1FA855}.em{color:var(--emg)}
.tl.lt,.ic.lt{color:#fff;border-color:rgba(255,255,255,.4)}
.ic{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;border:1.5px solid var(--line);color:var(--navy);flex:0 0 auto;transition:border-color .2s,color .2s}
.ic:hover{border-color:var(--teal);color:var(--teal)}.ic.w{color:#1FA855}
.bk{display:flex;align-items:center;gap:10px;white-space:nowrap}.bk>i{display:grid;place-items:center;width:40px;height:40px;border-radius:12px;background:var(--sky);color:var(--teal)}
.bk small{display:block;font-size:.64rem;letter-spacing:.1em;text-transform:uppercase;color:#7A8899;font-weight:700}.bk b{font:700 .94rem Outfit,sans-serif}
.bk-emg>i{background:#FDECEA;color:var(--emg)}.bk.dark{color:#fff}.bk.dark>i{background:rgba(255,255,255,.1);color:#7FD6DD}.bk.dark small{color:rgba(255,255,255,.6)}
.bk.card{padding:10px 16px 10px 10px;border:1.5px solid var(--line);border-radius:14px}
.lang{display:inline-flex;align-items:center;gap:6px;height:34px;padding:0 12px;border:1.5px solid var(--line);border-radius:999px;font:600 .8rem Inter,sans-serif;white-space:nowrap}
.lang .fa-chevron-down{font-size:.6rem}.lang.dark{border-color:rgba(255,255,255,.3);color:#fff}
.sr{display:flex;align-items:center;gap:10px;height:46px;padding:0 16px;border:1.5px solid var(--line);border-radius:999px;background:#fff;color:var(--body)}
.sr input{flex:1;border:0;outline:0;font:500 .88rem Inter,sans-serif;background:transparent;min-width:0}.sr i{color:var(--teal)}
.bg{display:grid;place-items:center;width:44px;height:44px;border:0;border-radius:12px;background:var(--sky);color:var(--navy);font-size:1.1rem;cursor:pointer}
.bg.lt{background:rgba(255,255,255,.15);color:#fff}
.mb{display:none}
.demo{height:200px;display:flex;align-items:center;justify-content:center;color:#94A3B4;font-size:.9rem;background:linear-gradient(180deg,#F4F7FA,#fff)}
body.overlay .demo{height:340px}
@media (max-width:1199px){
 .dk{display:none!important}.mb{display:flex;align-items:center;gap:10px;padding:10px 16px}.mb .lg img{height:42px}.d{padding:0!important;border:0}
 .mD,.mE,.mF,.mS{display:block;padding:0}.mD .r1,.mE .r1,.mF .r1,.mS .r1{display:flex;align-items:center;gap:10px;padding:10px 16px}
 .mB{justify-content:space-between}.mD .r2{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;padding:0 16px 12px}
 .mD .act{justify-content:center;min-height:40px;padding:0 8px;border:1.5px solid var(--line);border-radius:10px;font:700 .8rem Outfit,sans-serif;background:#fff}
 .mD .btn.act{background:var(--teal);border-color:var(--teal);color:#fff}
 .mE .r0{display:block;text-align:center;padding:7px 10px;background:var(--navy);color:#fff;font-size:.8rem}.mE .r0 i{color:#7FD6DD}
 .mF .mnav{display:flex;gap:4px;padding:0 10px 10px;overflow-x:auto}.mF .mnav a{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;font-size:.66rem;padding:6px 4px}
 .mF .mnav a i{color:var(--teal);font-size:1rem}
 .mS .sr{margin:0 16px 12px;height:40px}.mG{background:var(--navy)}
 body.overlay .mG{background:transparent}.demo{height:160px}body.overlay .demo{height:300px}
}
.dr{position:fixed;inset:0;z-index:50;display:none}.dr.open{display:block}.dr::before{content:"";position:absolute;inset:0;background:rgba(11,37,69,.45)}
.dr-p{position:absolute;top:0;right:0;bottom:0;width:min(340px,86%);background:#fff;display:flex;flex-direction:column;padding:16px}
.dr-h{display:flex;align-items:center;justify-content:space-between;padding-bottom:12px;border-bottom:1px solid var(--line)}.dr-h .lg img{height:40px}
.dr .nv{flex-direction:column;align-items:stretch;gap:0;margin-top:8px}.dr .nv a{padding:12px 4px;border-bottom:1px solid var(--line)}
.dr-f{margin-top:auto;display:grid;gap:10px}.dr-f .btn{justify-content:center}.dr-f small{text-align:center;color:var(--emg)}
.dr-x{width:40px;height:40px;border:0;border-radius:50%;background:var(--sky);font-size:1.2rem;cursor:pointer}
"""

DRAWER = (f'<div class="dr" id="dr" aria-hidden="true"><div class="dr-p"><div class="dr-h">{logo()}'
          f'<button class="dr-x js-close" type="button" aria-label="Close menu">&times;</button></div>{nav()}'
          f'<div class="dr-f">{book()}{tel()}{wa()}<small>24&times;7 Emergency +91 9211221553</small></div></div></div>')
JS = ("<script>document.addEventListener('click',function(e){var d=document.getElementById('dr');"
      "if(e.target.closest('.js-menu')){d.classList.add('open');d.setAttribute('aria-hidden','false');}"
      "else if(e.target.closest('.js-close')||e.target===d){d.classList.remove('open');d.setAttribute('aria-hidden','true');}});</script>")
HEAD = ('<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="robots" content="noindex,nofollow">'
        '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@500;600;700;800&display=swap">'
        '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">')


def page(k, d):
    num = f"{k + 1:02d}"
    body = d["body"]
    demo = ('<div class="demo"><div class="wrap" style="width:100%"><p style="margin:0;font:800 2rem Outfit,sans-serif;max-width:620px">'
            'Hospital page content starts here</p></div></div>' if body == "overlay"
            else '<div class="demo">Page content (unchanged) starts here</div>')
    header = f'<header class="d d{num}">{d["html"]}{mob(d["mobile"])}</header>'
    if body == "overlay":
        inner = f'<div style="position:relative">{header}{demo}</div>'
    else:
        inner = header + demo
    css = d["css"].replace(".d ", f".d{num} ").replace(".d{", f".d{num}{{").replace(".d,", f".d{num},")
    return (f'<!DOCTYPE html><html lang="en"><head>{HEAD}<title>Design {num} &middot; {d["name"]} &middot; Advitya header preview</title>'
            f'<style>{BASE}\n{css}</style></head><body class="{body}">{inner}{DRAWER}{JS}</body></html>')


INDEX_CSS = r"""
*{box-sizing:border-box}body{margin:0;background:#EEF3F8;font-family:Inter,system-ui,sans-serif;color:#0B2545}
a{color:inherit}.top{position:sticky;top:0;z-index:9;display:flex;flex-wrap:wrap;align-items:center;gap:14px;padding:14px 28px;background:#fff;border-bottom:1px solid #DCE3EB}
.top h1{margin:0 auto 0 0;font:800 1.1rem Outfit,sans-serif}.top p{margin:0;font-size:.84rem;color:#4A5A6E}
.tg{display:flex;padding:4px;border:1.5px solid #CFD8E3;border-radius:999px}.tg button{border:0;background:transparent;padding:8px 16px;border-radius:999px;font:700 .84rem Outfit,sans-serif;cursor:pointer;color:#0B2545}
.tg button.on{background:#0B2545;color:#fff}
.grid{display:grid;gap:22px;padding:24px 28px 60px;max-width:1400px;margin:0 auto}
body.desk .grid{grid-template-columns:1fr}body.mob .grid{grid-template-columns:repeat(auto-fill,minmax(300px,1fr))}
.card{background:#fff;border-radius:18px;padding:16px;box-shadow:0 14px 30px -24px rgba(11,37,69,.4)}
.cap{display:flex;align-items:baseline;gap:12px;margin:0 0 4px}.cap b{font:800 1.05rem Outfit,sans-serif;color:#0E9AA7}.cap h2{margin:0;font:800 1.05rem Outfit,sans-serif}
.cap a{margin-left:auto;font:700 .82rem Outfit,sans-serif;color:#0E9AA7;text-decoration:none;white-space:nowrap}
.card>p{margin:0 0 12px;font-size:.84rem;color:#4A5A6E}
.fw{position:relative;overflow:hidden;border:1px solid #DCE3EB;border-radius:12px;background:#fff}
.fw iframe{position:absolute;top:0;left:0;border:0;transform-origin:0 0}
"""
INDEX_JS = r"""
<script>
var mode='desk';
function fit(){document.querySelectorAll('.fw').forEach(function(w){var f=w.querySelector('iframe');
 var fwid=mode==='desk'?1280:390, fh=mode==='desk'?360:640;f.width=fwid;f.height=fh;
 var s=w.clientWidth/fwid;f.style.transform='scale('+s+')';w.style.height=(fh*s)+'px';});}
function setMode(m){mode=m;document.body.className=m;document.querySelectorAll('.tg button').forEach(function(b){b.classList.toggle('on',b.dataset.m===m);});
 requestAnimationFrame(fit);}
window.addEventListener('resize',fit);document.addEventListener('DOMContentLoaded',function(){setMode('desk');});
</script>"""


def index():
    cards = []
    for k, d in enumerate(D):
        num = f"{k + 1:02d}"
        cards.append(f'<section class="card" id="design-{num}"><div class="cap"><b>Design {num}</b><h2>{d["name"]}</h2>'
                     f'<a href="design-{num}.html" target="_blank" rel="noopener">Open design {num} &#8599;</a></div>'
                     f'<p>{d["about"]} Mobile: {MOBNAME[d["mobile"]]}.</p>'
                     f'<div class="fw"><iframe src="design-{num}.html" title="Design {num}: {d["name"]}" loading="lazy"></iframe></div></section>')
    return (f'<!DOCTYPE html><html lang="en"><head>{HEAD}<title>Advitya &middot; 50 header designs (preview)</title>'
            f'<style>{INDEX_CSS}</style></head><body class="desk"><div class="top"><h1>Advitya locality pages &middot; 50 header designs</h1>'
            f'<p>Preview only &mdash; the 50 location pages are not changed.</p>'
            f'<div class="tg"><button type="button" data-m="desk" onclick="setMode(\'desk\')" class="on">Desktop</button>'
            f'<button type="button" data-m="mob" onclick="setMode(\'mob\')">Mobile</button></div></div>'
            f'<div class="grid">{"".join(cards)}</div>{INDEX_JS}</body></html>')


MOBNAME = {"A": "logo, call and menu", "B": "menu, centred logo, call", "C": "logo, Book and menu",
           "D": "logo and menu with a Call / WhatsApp / Book row", "E": "emergency strip above logo and menu",
           "F": "logo and menu with an icon menu row", "G": "dark bar with logo chip", "S": "logo and menu with a search row"}


def main():
    os.makedirs(OUT, exist_ok=True)
    for k, d in enumerate(D):
        open(os.path.join(OUT, f"design-{k + 1:02d}.html"), "w", encoding="utf-8").write(page(k, d))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index())
    print(f"built {len(D)} designs and previews/headers/index.html")


if __name__ == "__main__":
    main()
