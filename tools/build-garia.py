#!/usr/bin/env python3
"""Build locations/hospital-in-garia.html.

    python3 tools/build-garia.py        (run from the site root)

A hand-designed page ("bento": a warm sand page of rounded tiles,
css/garia.css). Like tools/build-station-road.py it borrows three things
from locations/hospital-in-subuddhipur.html so they never drift: the <head>
boilerplate with the single GTM include, the site header and footer, and
the Appointment and Enquiry Form section that every locality page shares
(js/appointment-form.js). Everything in <main> is written here.

The page leads with keyhole (laparoscopic) surgery, the care focus the
generator gave Garia. All facts are ones the Subuddhipur page already
states; there are no distances, travel times, reviews or new claims.
tools/build-locality-pages.py lists Garia under CUSTOM, so it neither
overwrites nor removes this page.
"""
import html
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("loc", os.path.join(ROOT, "tools", "build-locality-pages.py"))
loc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(loc)
sub1, rep1 = loc.sub1, loc.rep1
ld = loc.ld

X = "Garia"
NAME = "hospital-in-garia.html"
TITLE = "Multispeciality Hospital for Garia Patients | Advitya Hospital Baruipur"
DESC = ("Multispeciality hospital for Garia patients: keyhole surgery for hernia, gallbladder, appendix "
        "and piles, with ICU back-up. Advitya Hospital Baruipur, call +91 9211221552.")
SOCIAL = ("For families in Garia: keyhole (laparoscopic) surgery for hernia, gallbladder, appendix, and piles "
          "and fistula conditions, with an ICU in the same building, at Advitya Hospital Baruipur on Kulpi Road.")

TEL = '<a href="tel:+919211221552">+91 9211221552</a>'
EMG = '<a href="tel:+919211221553">+91 9211221553</a>'
WA = '<a href="https://wa.me/919211221551" target="_blank" rel="noopener noreferrer">+91 9211221551</a>'
DIR = "https://www.google.com/maps/dir/?api=1&amp;destination=22.3470699%2C88.4400202"
LAP = "General and Laparoscopic Surgery"

CONDITIONS = [
    ("hernia", "Hernia", "fa-shield-heart", "hernia-surgery",
     "Hernia surgery is treated in general and laparoscopic surgery, by keyhole surgery where it is suitable."),
    ("gallbladder", "Gallbladder", "fa-droplet", "gallbladder-surgery",
     "Gallbladder surgery is carried out in general and laparoscopic surgery and in surgical gastroenterology."),
    ("appendix", "Appendix", "fa-circle-nodes", "appendix-surgery",
     "Appendix surgery, with the operation theatre equipped for both keyhole and open procedures."),
    ("piles", "Piles and fistula", "fa-hand-holding-medical", "piles-fistula-care",
     "Piles and fistula care is part of general and laparoscopic surgery at the hospital."),
]

DEPTS = [
    ("Surgical Gastroenterology", "Dr. Deeksha Kapoor"),
    ("GI, Liver and Pancreatic Surgery", "Dr. Deeksha Kapoor"),
    ("GI Cancer Surgery", "Dr. Deeksha Kapoor"),
    ("General and Laparoscopic Surgery", "Dr. Agniva Mukhopadhyay and Dr. Ratan Naskar"),
    ("Urology and Andrology", "Dr. Prabir Basu"),
    ("Trauma Surgery and Critical Care", "Emergency line +91 9211221553"),
]

DOCTORS = [
    ("Dr. Prabir Basu", "dr-prabir-basu", "Urologist, Urological Surgeon and Andrologist",
     "MBBS, MS (General Surgery), DNB (Urology / Genito-Urinary Surgery)", "Urology and Andrology",
     "dr-prabir-basu"),
    ("Dr. Suman Meyur", "dr-suman-meyur", "Specialist Consultant &mdash; Medical Oncology", "MBBS, MD (Oncology)",
     "Medical Oncology", "dr-soman-mayur"),
    ("Dr. Alapan Halder", "dr-alapan-halder", "Obstetrician, Gynaecologist and Laparoscopic Surgeon",
     "MBBS (Hons), MS (Obstetrics and Gynaecology), DNB, FMAS", "Gynaecology", "dr-alapan-halder"),
]

FAQS = [
    ("Which hospital can patients from Garia visit for keyhole surgery?",
     "Advitya Hospital Baruipur welcomes patients from Garia. General and laparoscopic surgery is one of its six "
     "confirmed specialities, and its operation theatre is equipped for laparoscopic (keyhole) and open "
     "procedures. The address is Kulpi Road, Puratan Bazar, Subuddhipur, Baruipur, South 24 Parganas, West "
     "Bengal &ndash; 700144."),
    ("Which conditions are treated by keyhole surgery?",
     "Hernia, gallbladder, appendix, and piles and fistula conditions are treated in general and laparoscopic "
     "surgery. Your surgeon will advise whether keyhole surgery is suitable for you."),
    ("Who are the surgeons?",
     "Dr. Agniva Mukhopadhyay (MBBS, DNB (General Surgery), MCh) and Dr. Ratan Naskar (MBBS, MS (General "
     "Surgery)) are senior consultants in general surgery at the hospital."),
    ("How do I get to the hospital from Garia?",
     "The hospital is on Kulpi Road at Puratan Bazar, Subuddhipur, Baruipur. Tap Get directions in the "
     f"<a href=\"#location\">location section</a> to open the route in Google Maps, or call {TEL} for help "
     "finding it."),
    ("Who do I call in an emergency?",
     f"Call the emergency line, {EMG}. It is answered 24&times;7, and an emergency doctor is on site at all "
     "hours. Ambulance services are available &mdash; call the hospital to arrange one."),
    ("How do I book an appointment?",
     f"Call {TEL}, send a WhatsApp message to {WA}, or fill in the <a href=\"#appointment\">appointment form</a> "
     "on this page. The hospital team will call you to confirm the date and time."),
    ("What are the OPD days and timings?",
     "OPD is by appointment. For most doctors the schedule is not fixed: choose a preferred date and the "
     "hospital will confirm availability when it calls you. Confirmed schedules are published on the "
     "<a href=\"../opd-schedule.html\">OPD Schedule</a> page."),
    ("Can I send my reports before I visit?",
     f"Yes. Send your reports on WhatsApp to {WA}, and mention them in the "
     "<a href=\"#appointment\">appointment form</a>."),
    ("Is cashless treatment available with health insurance?",
     "Cashless treatment is possible only when your insurance company or TPA is accepted by the hospital. The "
     f"list of accepted companies and TPA partners will be published once confirmed. To check yours, call {TEL}."),
    ("What should I bring for an admission?",
     "A government photo ID of the patient, such as an Aadhaar card or a Voter ID card. Any previous medical "
     "reports and prescriptions are also helpful."),
]


def book(dept=None, doctor=None):
    attrs = ""
    if doctor:
        attrs += f' data-doctor="{html.escape(doctor)}"'
    if dept:
        attrs += f' data-dept="{html.escape(dept)}"'
    return f'href="#appointment"{attrs}'


def main_html(form):
    o = []
    a = o.append
    a('    <main id="main">')

    # 1. hero: open copy on the left; the photo on the right in a layered frame
    chips = "".join(f'\n                        <li><a href="#cond-{k}">{n}</a></li>' for k, n, *_ in CONDITIONS)
    a(f'''
    <section class="gr-hero" aria-labelledby="gr-title">
        <div class="gr-wrap gr-hero-grid">
            <div class="gr-copy" data-aos="fade-up">
                <span class="gr-kicker">Garia &middot; Advitya Hospital Baruipur</span>
                <h1 class="gr-h1" id="gr-title">Multispeciality hospital <em>for Garia families</em></h1>
                <p class="gr-lede">For patients from Garia, <b>Advitya Hospital Baruipur</b> on Kulpi Road treats
                    hernia, gallbladder, appendix, and piles and fistula conditions &mdash; by keyhole
                    (laparoscopic) surgery where it is suitable, with an ICU in the same building.</p>
                <div class="gr-acts">
                    <a class="gr-btn gr-btn--solid" {book(LAP)}><i class="fa-regular fa-calendar-check"
                            aria-hidden="true"></i> Book an appointment</a>
                    <a class="gr-btn gr-btn--ghost gr-btn--wa" href="https://wa.me/919211221551" target="_blank"
                        rel="noopener noreferrer"><i class="fa-brands fa-whatsapp" aria-hidden="true"></i> WhatsApp us</a>
                </div>
                <ul class="gr-chips" aria-label="Conditions treated">{chips}
                </ul>
            </div>
            <div class="gr-arch-col">
                <div class="gr-arch">
                    <figure class="gr-arch-ph">
                        <img src="../images/locality/advitya-hospital-baruipur.webp" width="720" height="1280"
                            alt="Advitya Hospital Baruipur building on Kulpi Road, Puratan Bazar" fetchpriority="high">
                        <figcaption><i class="fa-solid fa-location-dot" aria-hidden="true"></i>
                            <span><b>Kulpi Road, Puratan Bazar</b>Subuddhipur, Baruipur &ndash; 700144</span></figcaption>
                    </figure>
                </div>
                <a class="alp-btn alp-btn--primary alp-hero-doc" href="../dr-deeksha-kapoor.html">Explore Dr. Deeksha Kapoor&rsquo;s
                    profile <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
            </div>
        </div>
    </section>''')

    # 2. keyhole surgery: conditions and the two surgeons
    conds = "".join(f'''
                <article class="gr-tile gr-cond" id="cond-{k}" data-aos="fade-up">
                    <span class="gr-cond-ic"><i class="fa-solid {ic}" aria-hidden="true"></i></span>
                    <h3>{n}</h3>
                    <p>{text}</p>
                    <div class="gr-cond-acts">
                        <a href="../treatment-{page}.html">About the treatment</a>
                        <a {book(LAP)}>Book</a>
                    </div>
                </article>''' for k, n, ic, page, text in CONDITIONS)
    surgeons = "".join(f'''
                    <div class="gr-surgeon">
                        <img src="../images/locality/{img}-profile.webp" width="240" height="288" alt="{n}" loading="lazy">
                        <div><b>{n}</b><span>Senior Consultant &mdash; General Surgery<br>{q}</span>
                            <a {book(LAP, n)}>Book with {' '.join(n.split()[:2])} <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a></div>
                    </div>''' for n, img, q in (
        ("Dr. Agniva Mukhopadhyay", "dr-agniva-mukhopadhyay", "MBBS, DNB (General Surgery), MCh"),
        ("Dr. Ratan Naskar", "dr-ratan-naskar", "MBBS, MS (General Surgery)")))
    a(f'''
    <section class="gr-sec" id="keyhole" aria-labelledby="gr-key-title">
        <div class="gr-wrap">
            <div class="gr-head" data-aos="fade-up">
                <div>
                    <span class="gr-kicker">Keyhole surgery</span>
                    <h2 class="gr-h2" id="gr-key-title">Common conditions, treated with care</h2>
                </div>
                <p>Most people who need one of these operations want to know two things: who will operate, and
                    whether it can be keyhole. Patients from Garia can ask both at the hospital.</p>
            </div>
            <div class="gr-conds">{conds}
                <div class="gr-tile gr-surgeons" data-aos="fade-up">
                    <div>
                        <h3>Your keyhole surgeons</h3>
                        <p>General and laparoscopic surgery at Advitya Hospital Baruipur is led by two senior
                            consultants.</p>
                    </div>{surgeons}
                </div>
            </div>
        </div>
    </section>''')

    # 3. how a visit works
    a(f'''
    <section class="gr-sec" id="visit" aria-labelledby="gr-visit-title">
        <div class="gr-wrap">
            <div class="gr-tile gr-visit" data-aos="fade-up">
                <span class="gr-kicker">From Garia to the hospital</span>
                <h2 class="gr-h2" id="gr-visit-title">How a visit works</h2>
                <ol class="gr-steps">
                    <li><h3>Book</h3>
                        <p>Call {TEL}, WhatsApp {WA}, or send the <a href="#appointment">appointment form</a>.</p></li>
                    <li><h3>Confirm</h3>
                        <p>The hospital team calls you back to confirm the date and time of your OPD visit.</p></li>
                    <li><h3>Consult and test</h3>
                        <p>Labs, X-ray and ECG are on site, with endoscopy, colonoscopy and ERCP.</p></li>
                    <li><h3>Treatment</h3>
                        <p>An operation theatre for keyhole and open surgery, and an ICU with ventilator support in
                            the same building.</p></li>
                </ol>
            </div>
        </div>
    </section>''')

    # 4. departments
    depts = "".join(f'''
                <a class="gr-tile gr-dept" {book(d)}>
                    <small>{n:02d}</small>
                    <b>{d}</b>
                    <span>{who}</span>
                    <i class="fa-solid fa-arrow-right" aria-hidden="true"></i>
                </a>''' for n, (d, who) in enumerate(DEPTS, 1))
    a(f'''
    <section class="gr-sec" id="departments" aria-labelledby="gr-dept-title">
        <div class="gr-wrap">
            <div class="gr-head" data-aos="fade-up">
                <div>
                    <span class="gr-kicker">Specialities</span>
                    <h2 class="gr-h2" id="gr-dept-title">Six departments, one address</h2>
                </div>
                <p>Every department below sees patients at Advitya Hospital Baruipur. Tap one to book it, or see
                    <a href="../departments.html">all departments and treatments</a>.</p>
            </div>
            <div class="gr-depts" data-aos="fade-up">{depts}
            </div>
            <p class="gr-also"><b>Also at the hospital:</b> <span>Gynaecology</span><span>Orthopaedics</span>
                <span>Paediatrics</span><span>Internal Medicine</span><span>Neurology</span><span>Cardiology</span></p>
        </div>
    </section>''')

    # 5. facilities: a directory board, the confirmed facilities grouped
    groups = [
        ("fa-heart-pulse", "Critical care", [
            ("fa-bed-pulse", "ICU", "Critical care with ventilator support"),
            ("fa-baby", "Neonatal ICU", "Intensive care for newborns who need it"),
            ("fa-user-doctor", "Emergency doctor", "On site 24&times;7"),
            ("fa-truck-medical", "Ambulance services", "Call the hospital to arrange one")]),
        ("fa-scissors", "Surgery", [
            ("fa-scissors", "Operation theatre", "Equipped for laparoscopic (keyhole) and open procedures"),
            ("fa-hand-holding-medical", "Pain management", "Part of the hospital&rsquo;s support services")]),
        ("fa-microscope", "Diagnostics", [
            ("fa-vial", "Labs", "All diagnostic blood tests"),
            ("fa-x-ray", "X-ray", "On site"),
            ("fa-heart-circle-check", "ECG", "On site"),
            ("fa-microscope", "Endoscopy", "Endoscopy, colonoscopy and ERCP"),
            ("fa-user-doctor", "Interventional radiologist", "On site")]),
        ("fa-leaf", "Recovery &amp; support", [
            ("fa-apple-whole", "Dietician", "One of the hospital&rsquo;s support services"),
            ("fa-person-walking", "Physiotherapy", "One of the hospital&rsquo;s support services")]),
    ]
    cols = []
    for gi, (gic, gname, items) in enumerate(groups):
        lis = "".join(f'''
                            <li><i class="fa-solid {ic}" aria-hidden="true"></i><span><b>{n}</b>{d}</span></li>'''
                      for ic, n, d in items)
        cols.append(f'''
                    <div class="gr-dir-col">
                        <h3><i class="fa-solid {gic}" aria-hidden="true"></i>{gname}<small>{len(items)}</small></h3>
                        <ul>{lis}
                        </ul>
                    </div>''')
    a(f'''
    <section class="gr-sec" id="facilities" aria-labelledby="gr-fac-title">
        <div class="gr-wrap">
            <div class="gr-dir" data-aos="fade-up">
                <div class="gr-dir-head">
                    <div>
                        <span class="gr-kicker">Facilities and patient care</span>
                        <h2 class="gr-h2" id="gr-fac-title">What is in the building</h2>
                    </div>
                    <p>Facilities confirmed at Advitya Hospital Baruipur, Kulpi Road. More will be added as the
                        hospital confirms them.</p>
                </div>
                <div class="gr-dir-cols">{"".join(cols)}
                </div>
                <p class="gr-dir-note"><i class="fa-solid fa-circle-info" aria-hidden="true"></i><span><b>Rooms and
                    wards:</b> details will be published once they are confirmed. To ask about a bed, call
                    <a href="tel:+919211221552">+91 9211221552</a>.</span></p>
            </div>
        </div>
    </section>''')

    # 6. doctors
    docs = "".join(f'''
                <article class="gr-tile gr-doc">
                    <span class="gr-doc-ph"><img src="../images/locality/{img}-profile.webp" width="240" height="288"
                            alt="{n}" loading="lazy"></span>
                    <h3>{n}</h3>
                    <p class="gr-doc-role">{role}</p>
                    <p class="gr-doc-q">{q}</p>
                    <div class="gr-doc-acts">
                        <a {book(dept, n)}>Book</a>
                        <a href="../doctors.html#{anchor}">Profile</a>
                    </div>
                </article>''' for n, img, role, q, dept, anchor in DOCTORS)
    a(f'''
    <section class="gr-sec" id="doctors" aria-labelledby="gr-doc-title">
        <div class="gr-wrap">
            <div class="gr-head" data-aos="fade-up">
                <div>
                    <span class="gr-kicker">Specialists</span>
                    <h2 class="gr-h2" id="gr-doc-title">More consultants at the hospital</h2>
                </div>
                <p>OPD days are confirmed when you book. <a href="../doctors.html">See all doctors</a>.</p>
            </div>
            <div class="gr-docs" data-aos="fade-up">
                <article class="gr-tile gr-doc gr-doc--lead">
                    <span class="gr-doc-ph"><img src="../images/dr-deeksha-kapoor-1024.webp" width="1023" height="1537"
                            alt="Dr. Deeksha Kapoor, CEO and Medical Head of Advitya Healthcares" loading="lazy"></span>
                    <div>
                        <h3>Dr. Deeksha Kapoor</h3>
                        <p class="gr-doc-role">CEO &amp; Medical Head &middot; Surgical Gastroenterology &amp; GI
                            Surgical Oncology</p>
                        <ul>
                            <li>MBBS, DNB (General Surgery)</li>
                            <li>DNB (Surgical Gastroenterology) &mdash; National Gold Medalist</li>
                            <li>Fellowship in HPB Surgical Oncology, Tata Memorial Hospital, Mumbai</li>
                        </ul>
                        <div class="gr-doc-acts">
                            <a {book("Surgical Gastroenterology", "Dr. Deeksha Kapoor")}>Book</a>
                            <a href="../dr-deeksha-kapoor.html">Full profile</a>
                        </div>
                    </div>
                </article>{docs}
            </div>
        </div>
    </section>''')

    # 7. why consider
    reasons = [
        ("Keyhole and open surgery", "An operation theatre equipped for laparoscopic and open procedures."),
        ("Two senior general surgeons", "Dr. Agniva Mukhopadhyay and Dr. Ratan Naskar, in general and "
                                        "laparoscopic surgery."),
        ("ICU with ventilator support", "Critical care in the same building, and a Neonatal ICU for newborns."),
        ("Emergency cover, 24&times;7", f"Call {EMG} at any hour. Ambulance services are available."),
        ("Tests under one roof", "Labs for all diagnostic blood tests, X-ray and ECG, with endoscopy."),
        ("A gold-medalist GI surgeon", "Surgical gastroenterology under Dr. Deeksha Kapoor, National Gold "
                                       "Medalist, with a fellowship at Tata Memorial Hospital, Mumbai."),
    ]
    lis = "".join(f'''
                    <li><i class="fa-solid fa-circle-check" aria-hidden="true"></i>
                        <div><h3>{h}</h3><p>{p}</p></div></li>''' for h, p in reasons)
    a(f'''
    <section class="gr-sec" id="why" aria-labelledby="gr-why-title">
        <div class="gr-wrap">
            <div class="gr-tile gr-why" data-aos="fade-up">
                <div>
                    <span class="gr-kicker">Why Advitya</span>
                    <h2 class="gr-h2" id="gr-why-title">Why Garia families consider Advitya</h2>
                    <p>Each point is a facility or service the hospital has already confirmed.</p>
                    <p class="gr-motto">Early diagnosis, precise treatment, compassionate care.</p>
                </div>
                <ul>{lis}
                </ul>
            </div>
        </div>
    </section>''')

    # 8. the shared Appointment and Enquiry Form
    a("\n" + form.rstrip("\n"))

    # 9. location
    a(f'''
    <section class="gr-sec" id="location" aria-labelledby="gr-loc-title">
        <div class="gr-wrap gr-loc">
            <div class="gr-tile gr-loc-card" data-aos="fade-up">
                <span class="gr-kicker">Address and directions</span>
                <h2 class="gr-h2" id="gr-loc-title">Find the hospital from Garia</h2>
                <p>Open the route in Google Maps from where you are in Garia, or call the hospital for help.</p>
                <dl>
                    <dt>Address</dt>
                    <dd>Advitya Hospital Baruipur, Kulpi Road, Puratan Bazar, Subuddhipur, Baruipur, South 24
                        Parganas, West Bengal &ndash; 700144</dd>
                    <dt>Call</dt>
                    <dd>{TEL} &middot; Emergency {EMG}</dd>
                    <dt>OPD</dt>
                    <dd>By appointment &mdash; the hospital confirms the date and time</dd>
                </dl>
                <div class="gr-acts">
                    <a class="gr-btn gr-btn--solid" href="{DIR}" target="_blank" rel="noopener noreferrer"><i
                            class="fa-solid fa-diamond-turn-right" aria-hidden="true"></i> Get directions</a>
                    <a class="gr-btn gr-btn--ghost" href="../our-network.html">Other centres</a>
                </div>
            </div>
            <div class="gr-tile gr-loc-map" data-aos="fade-up" data-aos-delay="80">
                <iframe src="https://maps.google.com/maps?q=Advitya+Hospital,+Baruipur&amp;z=17&amp;output=embed"
                    loading="lazy" referrerpolicy="no-referrer-when-downgrade"
                    title="Map of Advitya Hospital Baruipur, Kulpi Road, Puratan Bazar"></iframe>
            </div>
        </div>
    </section>''')

    # 10. questions
    qs = "".join(f'''
                <details class="gr-q"{" open" if i == 0 else ""}>
                    <summary><h3>{q}</h3></summary>
                    <p>{ans}</p>
                </details>''' for i, (q, ans) in enumerate(FAQS))
    a(f'''
    <section class="gr-sec" id="faq" aria-labelledby="gr-faq-title">
        <div class="gr-wrap gr-faq">
            <div class="gr-faq-side" data-aos="fade-up">
                <span class="gr-kicker">Questions</span>
                <h2 class="gr-h2" id="gr-faq-title">Before you come from Garia</h2>
                <p>More answers on the <a class="gr-link" href="../faqs.html">FAQs page</a>.</p>
                <div class="gr-tile gr-help">
                    <b>Still have a question?</b>
                    <a href="tel:+919211221552"><i class="fa-solid fa-phone" aria-hidden="true"></i> Call +91 9211221552</a>
                    <a href="https://wa.me/919211221551" target="_blank" rel="noopener noreferrer"><i
                            class="fa-brands fa-whatsapp" aria-hidden="true"></i> WhatsApp +91 9211221551</a>
                </div>
            </div>
            <div class="gr-qs" data-aos="fade-up" data-aos-delay="80">{qs}
            </div>
        </div>
    </section>
''')
    return "\n".join(o) + "\n"


def main():
    t = open(loc.TEMPLATE, encoding="utf-8").read()
    head = t[:t.index('    <main id="main">')]
    tail = t[t.index('    </main>'):]

    # the shared appointment section, pointed at this page
    m = re.search(r'[ \t]*<section class="alp-sec alp-appt" id="appointment".*?</section>\n', t, re.S)
    if not m:
        sys.exit("template changed: appointment section not found")
    form = m.group(0).replace("hospital-in-subuddhipur.html", NAME)
    form = rep1('<input type="hidden" name="locality" value="Subuddhipur">',
                f'<input type="hidden" name="locality" value="{X}">', form, "locality field")

    head = head.replace("Hospital in Subuddhipur, Baruipur | Advitya Hospital Baruipur", TITLE)
    for pat, val, what in (
            (r'(<meta name="description" content=")[^"]*', DESC, "meta description"),
            (r'(<meta property="og:description" content=")[^"]*', SOCIAL, "og description"),
            (r'(<meta name="twitter:description" content=")[^"]*', SOCIAL, "twitter description")):
        mm = re.search(pat, head)
        if not mm:
            sys.exit(f"template changed: {what}")
        head = head[:mm.start()] + mm.group(1) + html.escape(val) + head[mm.end():]
    head = sub1(r'"description": "Advitya Hospital is in Subuddhipur[^"]*"',
                '"description": ' + json.dumps(DESC), head, "schema description")
    head = rep1('"name": "Subuddhipur, Baruipur, South 24 Parganas, West Bengal"',
                '"name": "Garia, West Bengal"', head, "areaServed")
    head = rep1('"name": "Hospital in Subuddhipur", "item"',
                '"name": "Multispeciality Hospital for Garia", "item"', head, "breadcrumb name")
    head = head.replace("hospital-in-subuddhipur.html", NAME)
    head = sub1(r'"mainEntity": \[.*?\n          \]', loc.faq_schema(FAQS), head, "FAQ schema")
    # locality.css stays for the appointment section; this page's own style follows
    link = re.search(r'<link rel="stylesheet" href="\.\./css/locality\.css\?v=\d+">', head)
    if not link:
        sys.exit("template changed: stylesheet link not found")
    head = head[:link.end()] + '\n    <link rel="stylesheet" href="../css/garia.css?v=11">' + head[link.end():]
    head = rep1('<body class="hv-light alp-page has-mbar">', '<body class="hv-light gr-page has-mbar">', head, "body")

    page = head + main_html(form) + tail
    page = ld.apply(page, "Garia")   # the doctors section every locality page shares
    out = os.path.join(ROOT, "locations", NAME)
    open(out, "w", encoding="utf-8").write(page)
    print("built", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main()
