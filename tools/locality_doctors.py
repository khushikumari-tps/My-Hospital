"""The doctors section shared by every locality page (locations/*.html).

One design on all fifty pages, kept simple: a heading with a link to the
doctors page, Dr. Deeksha Kapoor's profile, then a card for each of ten
consultants (photo, name, speciality). Only the locality's name in the
intro line changes.

    import locality_doctors as ld
    page = ld.apply(page, "Atghara")

apply() swaps the page's <section id="doctors"> for this one and links
css/locality-doctors.css once. It is used by tools/build-locality-pages.py,
tools/build-garia.py and tools/build-station-road.py, and was run once on
the hand-built pages (Subuddhipur, Puratan Bazar, Khodar Bazar, Baruipur
Station Road).

Doctors, specialities and qualifications are as on doctors.html. When the
stylesheet changes, raise CSS_V here and re-run the builders (or apply()
on the hand-built pages).
"""
import html
import re

CSS_V = 2
CSS_LINK = f'<link rel="stylesheet" href="../css/locality-doctors.css?v={CSS_V}">'

SPEC_LABEL = {
    "general": "General Surgery",
    "uro": "Urology",
    "onco": "Medical Oncology",
    "gynae": "Gynaecology",
    "ortho": "Orthopaedics",
    "medgastro": "Medical Gastroenterology",
    "cardio": "Cardiology",
}

# the cards, in order: (anchor id on doctors.html, name, speciality, photo)
CARDS = [
    ("agniva-mukhopadhyay", "Dr. Agniva Mukhopadhyay", "general", "dr-agniva-mukhopadhyay-dept.webp"),
    ("ratan-naskar", "Dr. Ratan Naskar", "general", "dr-ratan-naskar-dept.webp"),
    ("prabir-basu", "Dr. Prabir Basu", "uro", "dr-prabir-basu-dept.webp"),
    ("soman-mayur", "Dr. Suman Meyur", "onco", "dr-suman-meyur-dept.webp"),
    ("alapan-halder", "Dr. Alapan Halder", "gynae", "dr-alapan-halder-dept.webp"),
    ("abhishek-sinha", "Dr. Abhishek Sinha", "medgastro", "dr-abhishek-sinha-dept.webp"),
    ("abhishek-naskar", "Dr. Abhishek Naskar", "cardio", "dr-abhishek-naskar-dept.webp"),
    ("joydeep-mondal", "Dr. Joydeep Mondal", "ortho", "dr-joydeep-mondal-dept.webp"),
    ("suday-mukhopadhyay", "Dr. Suday Mukhopadhyay", "ortho", "dr-suday-mukhopadhyay-dept.webp"),
    ("pradyumna-chakraborty", "Dr. Pradyumna Chakraborty", "ortho", "dr-pradyumna-chakraborty-dept.webp"),
]


def _card(anchor, name, spec, photo):
    label = SPEC_LABEL[spec]
    # data-fx-*: the hero search on the Subuddhipur and Puratan Bazar pages
    # (js/locality-fx.js) finds doctors by these
    return f"""                <li><a class="ld-doc" href="../doctors.html#dr-{anchor}" id="doc-{anchor}"
                        data-fx-name="{name}" data-fx-kind="Doctor &middot; {label}">
                        <span class="ld-doc-ph"><img src="../images/locality/{photo}" width="240" height="280"
                                alt="{name}" loading="lazy"></span>
                        <b>{name}</b>
                        <small>{label}</small>
                    </a></li>"""


def section(area):
    """The section's HTML for the page of `area` (a locality's name)."""
    area = html.escape(area)
    cards = "\n".join(_card(*c) for c in CARDS)
    return f"""<section class="ld-sec" id="doctors" aria-labelledby="ld-doc-title">
        <div class="ld-wrap">
            <header class="ld-head" data-aos="fade-up">
                <div>
                    <p class="ld-eyebrow">Our doctors</p>
                    <h2 class="ld-h2" id="ld-doc-title">Doctors at Advitya Hospital Baruipur</h2>
                    <p class="ld-sub">Consultants who see patients from {area} at the hospital on Kulpi Road. OPD
                        days are confirmed when you book.</p>
                </div>
                <a class="ld-all" href="../doctors.html">View all doctors <i class="fa-solid fa-arrow-right"
                        aria-hidden="true"></i></a>
            </header>

            <article class="ld-lead" id="doc-deeksha-kapoor" aria-labelledby="ld-lead-name"
                data-fx-name="Dr. Deeksha Kapoor" data-fx-kind="Doctor &middot; Surgical Gastroenterology"
                data-aos="fade-up">
                <figure class="ld-lead-ph">
                    <img src="../images/locality/dr-deeksha-kapoor-lead.webp" width="516" height="675"
                        alt="Dr. Deeksha Kapoor, surgical gastroenterologist, CEO and Medical Head of Advitya Healthcares"
                        loading="lazy">
                </figure>
                <div class="ld-lead-copy">
                    <p class="ld-lead-tag">Lead consultant &middot; Surgical Gastroenterology</p>
                    <h3 id="ld-lead-name">Dr. Deeksha Kapoor</h3>
                    <p class="ld-lead-role">CEO and Medical Head, Advitya Healthcares</p>
                    <p class="ld-lead-text">Surgical gastroenterology and GI surgical oncology at the hospital are
                        led by Dr. Deeksha Kapoor.</p>
                    <ul class="ld-lead-creds">
                        <li>MBBS, DNB (General Surgery)</li>
                        <li>DNB (Surgical Gastroenterology) &mdash; National Gold Medalist</li>
                        <li>Fellowship in HPB Surgical Oncology, Tata Memorial Hospital, Mumbai</li>
                    </ul>
                    <div class="ld-lead-acts">
                        <a class="ld-btn" href="#appointment" data-doctor="Dr. Deeksha Kapoor"
                            data-dept="Surgical Gastroenterology">Book a consultation</a>
                        <a class="ld-link" href="../dr-deeksha-kapoor.html">Full profile <i
                                class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
                    </div>
                </div>
            </article>

            <p class="ld-rule"><span>Consultants at the hospital</span></p>
            <ul class="ld-grid" data-aos="fade-up">
{cards}
            </ul>
        </div>
    </section>"""


SECTION_RE = re.compile(r'<section\b[^>]*\bid="doctors"[^>]*>.*?</section>', re.S)


def apply(page, area):
    """`page` with its doctors section replaced and the stylesheet linked."""
    matches = SECTION_RE.findall(page)
    if len(matches) != 1:
        raise ValueError(f"expected one <section id=\"doctors\">, found {len(matches)}")
    # a section that nests another <section> would be cut short by the pattern
    if matches[0].count("<section") != 1:
        raise ValueError("the doctors section contains a nested <section>")
    page = SECTION_RE.sub(lambda m: section(area), page, count=1)

    page = re.sub(r'<link rel="stylesheet" href="\.\./css/locality-doctors\.css\?v=\d+">', CSS_LINK, page)
    if CSS_LINK not in page:
        m = re.search(r'([ \t]*)<link rel="stylesheet" href="\.\./css/responsive\.css\?v=\d+">', page)
        if not m:
            raise ValueError("responsive.css link not found")
        page = page[:m.start()] + m.group(1) + CSS_LINK + "\n" + page[m.start():]

    # the first version had a finder with its own script; it is gone
    page = re.sub(r'[ \t]*<script src="\.\./js/locality-doctors\.js\?v=\d+"></script>\n', "", page)
    return page
