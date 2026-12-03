#!/usr/bin/env python3
"""Build locations/hospital-near-baruipur-station-road.html.

    python3 tools/build-station-road.py        (run from the site root)

A hand-designed page ("premium urban hospital", css/station-road.css). It
borrows three things from locations/hospital-in-subuddhipur.html so they
never drift: the <head> boilerplate with the single GTM include, the site
header and footer, and the appointment form (js/appointment-form.js).
Everything in <main> is written here, for this page only. All facts are
the ones the Subuddhipur page already states; no distances or travel times.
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
sub1, rep1, plain = loc.sub1, loc.rep1, loc.plain

NAME = "hospital-near-baruipur-station-road.html"
URL = f"{loc.SITE}/locations/{NAME}"
TITLE = "Hospital near Baruipur Station Road | Advitya Hospital Baruipur"
DESC = ("Advitya Hospital Baruipur on Kulpi Road, Puratan Bazar, for patients from Baruipur Station Road: "
        "24x7 emergency line, ICU and NICU, six surgical specialities. Call +91 9211221552.")
SOCIAL = ("A multispeciality hospital for the Baruipur Station Road side of town: 24x7 emergency line, ICU with "
          "ventilator support, keyhole and open surgery, endoscopy and diagnostics on Kulpi Road, Puratan Bazar.")

TEL = '<a href="tel:+919211221552">+91 9211221552</a>'
EMG = '<a href="tel:+919211221553">+91 9211221553</a>'
WA = '<a href="https://wa.me/919211221551" target="_blank" rel="noopener noreferrer">+91 9211221551</a>'
DIR = "https://www.google.com/maps/dir/?api=1&amp;destination=22.3470699%2C88.4400202"

FAQS = [
    ("Which hospital can I go to from Baruipur Station Road?",
     "Advitya Hospital Baruipur welcomes patients from Baruipur Station Road. It is a multispeciality hospital "
     "run by Advitya Healthcares Pvt Ltd, at Kulpi Road, Puratan Bazar, Subuddhipur, Baruipur, South 24 "
     "Parganas, West Bengal &ndash; 700144."),
    ("How do I get to the hospital from Baruipur Station Road?",
     "The hospital is on Kulpi Road at Puratan Bazar. Tap Get Directions in the "
     "<a href=\"#directions\">directions section</a> and Google Maps will plan the route from where you are. "
     f"If you cannot find it, call {TEL}."),
    ("Who do I call in an emergency?",
     f"Call the emergency line, {EMG}. It is answered 24&times;7, and an emergency doctor is on site at all "
     "hours. Ambulance services are available &mdash; call the hospital to arrange one."),
    ("How do I book an appointment?",
     f"Call {TEL}, send a WhatsApp message to {WA}, or fill in the <a href=\"#appointment\">booking form</a> on this "
     "page. The hospital team will call you to confirm the date and time."),
    ("Which specialities does the hospital have?",
     "Six confirmed specialities: surgical gastroenterology; GI, liver and pancreatic surgery; GI cancer "
     "surgery; general and laparoscopic surgery; urology and andrology; and trauma surgery and critical care. "
     "The hospital also lists gynaecology, orthopaedics, paediatrics, internal medicine, neurology and "
     "cardiology among its specialist services."),
    ("Is there an ICU and a Neonatal ICU?",
     "Yes. There is an ICU with critical care and ventilator support, and a Neonatal ICU for newborns who need "
     "intensive care."),
    ("What are the OPD days and timings?",
     "OPD is by appointment. For most doctors the schedule is not fixed: choose a preferred date and the "
     "hospital will confirm availability when it calls you. Confirmed schedules are published on the "
     "<a href=\"../opd-schedule.html\">OPD Schedule</a> page."),
    ("Can I send my reports before I come?",
     f"Yes. Send your reports on WhatsApp to {WA}, and mention them in the <a href=\"#appointment\">booking form</a>."),
    ("Is cashless treatment available with health insurance?",
     "Cashless treatment is possible only when your insurance company or TPA is accepted by the hospital. The "
     f"list of accepted companies and TPA partners will be published once confirmed. To check yours, call {TEL}."),
    ("What should I bring for an admission?",
     "A government photo ID of the patient, such as an Aadhaar card or a Voter ID card. Any previous medical "
     "reports and prescriptions are also helpful."),
]

SPECS = [
    ("gastro", "Surgical Gastroenterology", "Surgical Gastroenterology",
     "Surgical care for conditions of the digestive system.", "Dr. Deeksha Kapoor",
     [("Gallbladder surgery", "gallbladder-surgery"), ("Appendix surgery", "appendix-surgery"),
      ("Piles and fistula care", "piles-fistula-care")]),
    ("liver", "GI, Liver and Pancreatic Surgery", "GI, Liver and Pancreatic Surgery",
     "Surgery of the liver, pancreas and gallbladder.", "Dr. Deeksha Kapoor",
     [("Pancreatic and liver surgery", "pancreatic-liver-surgery"), ("Gallbladder surgery", "gallbladder-surgery")]),
    ("cancer", "GI Cancer Surgery", "GI Cancer Surgery",
     "Surgery for cancers of the digestive system, planned after staging and a review of your reports.",
     "Dr. Deeksha Kapoor", [("GI cancer surgery", "gi-cancer-surgery")]),
    ("keyhole", "General and Laparoscopic Surgery", "General and Laparoscopic Surgery",
     "Common surgical conditions, treated by keyhole (laparoscopic) surgery where it is suitable.",
     "Dr. Agniva Mukhopadhyay", [("Hernia surgery", "hernia-surgery"), ("Gallbladder surgery", "gallbladder-surgery"),
                                 ("Appendix surgery", "appendix-surgery"),
                                 ("Piles and fistula care", "piles-fistula-care")]),
    ("urology", "Urology and Andrology", "Urology and Andrology",
     "Care for urinary tract conditions and men&rsquo;s health.", "Dr. Prabir Basu",
     [("Urological treatment", "urological-treatment")]),
    ("trauma", "Trauma Surgery and Critical Care", "Trauma Surgery and Critical Care",
     "Surgical care for injuries and emergencies, with critical care support.", None,
     [("Trauma care", "trauma-care")]),
]

DOCTORS = [
    ("Dr. Agniva Mukhopadhyay", "agniva-mukhopadhyay", "Senior Consultant &mdash; General Surgery",
     "MBBS, DNB (General Surgery), MCh", "General and Laparoscopic Surgery", "dr-agniva-mukhopadhyay"),
    ("Dr. Ratan Naskar", "ratan-naskar", "Senior Consultant &mdash; General Surgery", "MBBS, MS (General Surgery)",
     "General and Laparoscopic Surgery", "dr-ratan-naskar"),
    ("Dr. Prabir Basu", "prabir-basu", "Urologist, Urological Surgeon and Andrologist",
     "MBBS, MS (General Surgery), DNB (Urology / Genito-Urinary Surgery)", "Urology and Andrology", "dr-prabir-basu"),
    ("Dr. Suman Meyur", "suman-meyur", "Specialist Consultant &mdash; Medical Oncology", "MBBS, MD (Oncology)",
     "Medical Oncology", "dr-soman-mayur"),
    ("Dr. Alapan Halder", "alapan-halder", "Obstetrician, Gynaecologist and Laparoscopic Surgeon",
     "MBBS (Hons), MS (Obstetrics and Gynaecology), DNB, FMAS", "Gynaecology", "dr-alapan-halder"),
]


def main_html(form, doctor_ids):
    o = []
    a = o.append
    a('    <main id="main">')

    # 1. hero
    a(f'''
    <section class="sr-hero" aria-labelledby="sr-title">
        <figure class="sr-hero-photo">
            <img src="../images/locality/advitya-hospital-baruipur.webp" width="720" height="1280"
                alt="Front of Advitya Hospital Baruipur on Kulpi Road, Puratan Bazar" fetchpriority="high">
        </figure>
        <div class="sr-wrap">
            <div class="sr-hero-in">
                <div class="sr-hero-copy">
                    <span class="sr-kicker">Advitya Hospital Baruipur</span>
                    <h1 class="sr-h1" id="sr-title">Hospital care for <em>Baruipur Station Road</em></h1>
                    <p class="sr-hero-lede">For the station side of Baruipur, Advitya Hospital is a
                        multispeciality hospital on Kulpi Road at Puratan Bazar: an emergency line answered day and night, an
                        ICU with ventilator support, and six surgical specialities under one roof.</p>
                    <div class="sr-hero-acts">
                        <a class="sr-btn sr-btn--blue" href="#appointment">Book an appointment
                            <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
                        <a class="sr-btn sr-btn--light" href="{DIR}" target="_blank"
                            rel="noopener noreferrer"><i class="fa-solid fa-diamond-turn-right"
                                aria-hidden="true"></i> Get directions</a>
                    </div>
                </div>
            </div>
            <div class="sr-hero-facts">
                <a href="tel:+919211221553"><small>Emergency, 24&times;7</small><b>+91 9211221553</b></a>
                <a href="tel:+919211221552"><small>Appointments</small><b>+91 9211221552</b></a>
                <a href="https://wa.me/919211221551" target="_blank" rel="noopener noreferrer"><small>WhatsApp</small><b>+91 9211221551</b></a>
                <div><small>Critical care</small><b>ICU + Neonatal ICU</b></div>
            </div>
        </div>
    </section>''')

    # 2. speciality navigation
    tabs = "".join(f'\n                <li><a href="#sp-{k}">{n}</a></li>' for k, n, *_ in SPECS)
    a(f'''
    <nav class="sr-tabs" aria-label="Specialities">
        <div class="sr-wrap">
            <ul>{tabs}
                <li><a href="#doctors">Doctors</a></li>
                <li><a href="#appointment">Book</a></li>
            </ul>
        </div>
    </nav>''')

    # 3. introduction
    a(f'''
    <section class="sr-sec" id="about" aria-labelledby="sr-about-title">
        <div class="sr-wrap sr-intro">
            <figure class="sr-intro-photo" data-aos="fade-up">
                <img src="../images/locality/advitya-hospital-baruipur.webp" width="720" height="1280"
                    alt="Advitya Hospital Baruipur signboard listing its services and facilities" loading="lazy">
                <figcaption>Kulpi Road, Puratan Bazar</figcaption>
            </figure>
            <div data-aos="fade-up" data-aos-delay="80">
                <span class="sr-kicker">The hospital</span>
                <h2 class="sr-h2" id="sr-about-title">One address for surgery, critical care and tests</h2>
                <p class="sr-lead">When someone in a family on Baruipur Station Road needs a surgeon or an
                    emergency doctor, it helps to already know which hospital to head for, and what it can
                    do when you arrive.</p>
                <p>Advitya Hospital Baruipur is a multispeciality hospital run by
                    <a href="../advitya-healthcares.html">Advitya Healthcares Pvt Ltd</a>, the group behind the
                    <a href="../pancrea-care.html">PancreaCare centre of excellence</a>. Consultations, scope
                    procedures, operations and ICU care all take place in the same building, so a patient is not
                    sent from one address to another.</p>
                <dl class="sr-address">
                    <dt>Address</dt>
                    <dd>Kulpi Road, Puratan Bazar, Subuddhipur, Baruipur, South 24 Parganas, West Bengal &ndash; 700144</dd>
                    <dt>OPD</dt>
                    <dd>By appointment &mdash; the hospital confirms the date and time</dd>
                    <dt>Email</dt>
                    <dd><a href="mailto:info@advityahealthcares.com">info@advityahealthcares.com</a></dd>
                </dl>
                <a class="sr-btn" href="../advitya-hospital-baruipur.html">About the hospital
                    <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
            </div>
        </div>
    </section>''')

    # 4. specialities
    rows = []
    for i, (k, n, dept, text, doc, tx) in enumerate(SPECS, 1):
        links = "".join(f'<a href="../treatment-{s}.html">{t}</a>' for t, s in tx)
        who = (f'<p class="sr-spec-doc"><i class="fa-solid fa-user-doctor" aria-hidden="true"></i>{doc}</p>' if doc
               else f'<p class="sr-spec-doc"><i class="fa-solid fa-phone-volume" aria-hidden="true"></i>Emergency {EMG}</p>')
        rows.append(f'''
                <li id="sp-{k}" data-aos="fade-up">
                    <span class="sr-spec-n" aria-hidden="true">{i:02d}</span>
                    <div>
                        <h3>{n}</h3>
                        {who}
                    </div>
                    <div>
                        <p>{text}</p>
                        <div class="sr-spec-tx">{links}</div>
                    </div>
                    <a class="sr-spec-go" href="#appointment" data-dept="{html.escape(dept)}" aria-label="Book {html.escape(n)}"><i
                            class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
                </li>''')
    a(f'''
    <section class="sr-sec" id="specialities" aria-labelledby="sr-spec-title" style="padding-top:0">
        <div class="sr-wrap">
            <div class="sr-spec-head" data-aos="fade-up">
                <div>
                    <span class="sr-kicker">Specialities</span>
                    <h2 class="sr-h2" id="sr-spec-title">Six departments,<br>confirmed and open</h2>
                </div>
                <p>Each department below sees patients at the hospital. Tap the arrow to book that department, or
                    see <a href="../departments.html">all departments and treatments</a>.</p>
            </div>
            <ol class="sr-spec">{"".join(rows)}
            </ol>
            <p class="sr-also" data-aos="fade-up"><b>Also at the hospital:</b> Gynaecology &middot; Orthopaedics
                &middot; Paediatrics &middot; Internal Medicine &middot; Neurology &middot; Cardiology</p>
        </div>
    </section>''')

    # 5. facilities
    a('''
    <section class="sr-sec sr-char" id="facilities" aria-labelledby="sr-fac-title">
        <div class="sr-wrap">
            <div class="sr-fac-top" data-aos="fade-up">
                <div>
                    <span class="sr-kicker">Facilities and patient care</span>
                    <h2 class="sr-h2" id="sr-fac-title">Built for the hours when it matters</h2>
                </div>
                <p>Facilities confirmed at Advitya Hospital Baruipur. More will be added here as the hospital
                    confirms them.</p>
            </div>
            <div class="sr-fac" data-aos="fade-up">
                <div><i class="fa-solid fa-heart-pulse" aria-hidden="true"></i>
                    <h3>ICU &amp; critical care</h3>
                    <p>Critical care with ventilator support.</p></div>
                <div><i class="fa-solid fa-baby" aria-hidden="true"></i>
                    <h3>Neonatal ICU</h3>
                    <p>Intensive care for newborns who need it.</p></div>
                <div><i class="fa-solid fa-scissors" aria-hidden="true"></i>
                    <h3>Operation theatre</h3>
                    <p>Equipped for laparoscopic (keyhole) and open procedures.</p></div>
                <div><i class="fa-solid fa-microscope" aria-hidden="true"></i>
                    <h3>Endoscopy</h3>
                    <p>Endoscopy, colonoscopy and ERCP.</p></div>
            </div>
            <div class="sr-fac-more" data-aos="fade-up">
                <div><h3>Diagnostics</h3>
                    <ul><li>Labs &ndash; all diagnostic blood tests</li><li>X-ray</li><li>ECG</li></ul></div>
                <div><h3>Support services</h3>
                    <ul><li>Pain management</li><li>Dietician</li><li>Physiotherapy</li><li>Ambulance services</li></ul></div>
                <div><h3>Also on site</h3>
                    <ul><li>Interventional radiologist</li><li>Emergency doctor, 24&times;7</li></ul></div>
            </div>
            <p class="sr-note"><b>Rooms and wards:</b> details will be published once they are confirmed. To ask
                about a bed, call the hospital.</p>
        </div>
    </section>''')

    # 6. doctors
    cards = []
    for n, img, role, quals, dept, anchor in DOCTORS:
        cards.append(f'''
                <article class="sr-doc">
                    <span class="sr-doc-ph"><img src="../images/locality/dr-{img}-profile.webp" width="240" height="288"
                            alt="{n}" loading="lazy"></span>
                    <h3>{n}</h3>
                    <p class="sr-doc-role">{role}</p>
                    <p>{quals}</p>
                    <a href="#appointment" data-doctor="{n}" data-dept="{html.escape(dept)}">Book
                        <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
                </article>''')
    a(f'''
    <section id="doctors" aria-labelledby="sr-doc-title">
        <div class="sr-lead-band">
            <figure>
                <img src="../images/dr-deeksha-kapoor-1024.webp" width="1023" height="1537"
                    alt="Dr. Deeksha Kapoor, surgical gastroenterologist, CEO and Medical Head of Advitya Healthcares"
                    loading="lazy">
            </figure>
            <div class="sr-lead-copy" data-aos="fade-up">
                <span class="sr-kicker">CEO &amp; Medical Head</span>
                <h2 class="sr-h2" id="sr-doc-title">Dr. Deeksha Kapoor</h2>
                <p class="sr-lead">Surgical gastroenterology and GI surgical oncology at the hospital are led by
                    Dr. Deeksha Kapoor.</p>
                <ul>
                    <li>MBBS, DNB (General Surgery)</li>
                    <li>DNB (Surgical Gastroenterology) &mdash; National Gold Medalist</li>
                    <li>Fellowship in HPB Surgical Oncology, Tata Memorial Hospital, Mumbai</li>
                </ul>
                <div class="sr-lead-acts">
                    <a class="sr-btn sr-btn--blue" href="#appointment" data-doctor="Dr. Deeksha Kapoor"
                        data-dept="Surgical Gastroenterology">Book a consultation</a>
                    <a class="sr-btn" href="../dr-deeksha-kapoor.html">Full profile
                        <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
                </div>
            </div>
        </div>
        <div class="sr-wrap sr-sec" style="padding-top:0">
            <div class="sr-docs" data-aos="fade-up">{"".join(cards)}
            </div>
            <p class="sr-docs-more">Consultants in orthopaedics, internal medicine, paediatric surgery, cardiology,
                ENT and more also see patients at the hospital. <a href="../doctors.html">See all doctors</a>.
                OPD days are confirmed when you book.</p>
        </div>
    </section>''')

    # 7. why consider
    a(f'''
    <section class="sr-sec sr-dark" id="why" aria-labelledby="sr-why-title">
        <div class="sr-wrap sr-why">
            <div data-aos="fade-up">
                <span class="sr-kicker">Why consider Advitya</span>
                <h2 class="sr-h2" id="sr-why-title">Six facts, nothing promised for later</h2>
                <p>Every point here is a facility or service the hospital has already confirmed. The
                    hospital&rsquo;s own line for it: early diagnosis, precise treatment, compassionate care.</p>
                <a class="sr-btn sr-btn--light" href="tel:+919211221552"><i class="fa-solid fa-phone"
                        aria-hidden="true"></i> +91 9211221552</a>
            </div>
            <ol class="sr-why-list" data-aos="fade-up" data-aos-delay="80">
                <li><h3>An emergency line that is answered</h3>
                    <p>{EMG}, at any hour, with an emergency doctor on site 24&times;7.</p></li>
                <li><h3>Ventilator-supported ICU</h3>
                    <p>Critical care with ventilator support, and a Neonatal ICU for newborns.</p></li>
                <li><h3>Keyhole and open surgery</h3>
                    <p>An operation theatre equipped for laparoscopic and open procedures.</p></li>
                <li><h3>A gold-medalist GI surgeon</h3>
                    <p>Surgical gastroenterology under Dr. Deeksha Kapoor, with a fellowship in HPB surgical
                        oncology from Tata Memorial Hospital, Mumbai.</p></li>
                <li><h3>Scopes and tests on site</h3>
                    <p>Endoscopy, colonoscopy and ERCP, with labs, X-ray and ECG.</p></li>
                <li><h3>Ambulance services</h3>
                    <p>Available on request &mdash; call the hospital to arrange one.</p></li>
            </ol>
        </div>
    </section>''')

    # 8. booking
    a(f'''
    <section class="sr-sec" id="appointment" aria-labelledby="sr-book-title">
        <div class="sr-wrap">
            <div class="sr-book" data-aos="fade-up">
                <div class="sr-book-side">
                    <span class="sr-kicker">Appointments and emergencies</span>
                    <h2 class="sr-h2" id="sr-book-title">Book a visit, or call now</h2>
                    <p>Send the form and the hospital team will call you to confirm the date and time. If you
                        have scans or pathology reports, send them on WhatsApp first so a consultant can read
                        them.</p>
                    <ul class="sr-lines">
                        <li><small>Emergency, 24&times;7</small><a href="tel:+919211221553">+91 9211221553</a></li>
                        <li><small>Appointments</small><a href="tel:+919211221552">+91 9211221552</a></li>
                        <li><small>WhatsApp</small><a href="https://wa.me/919211221551" target="_blank"
                                rel="noopener noreferrer">+91 9211221551</a></li>
                    </ul>
                </div>
                <div class="sr-book-form">
{form}
                </div>
            </div>
        </div>
    </section>''')

    # 9. directions
    a(f'''
    <section class="sr-sec" id="directions" aria-labelledby="sr-map-title" style="padding-top:0">
        <div class="sr-wrap sr-map">
            <div data-aos="fade-up">
                <span class="sr-kicker">Address and directions</span>
                <h2 class="sr-h2" id="sr-map-title">Kulpi Road, Puratan Bazar</h2>
                <p class="sr-lead">Advitya Hospital Baruipur, Kulpi Road, Puratan Bazar, Subuddhipur, Baruipur,
                    South 24 Parganas, West Bengal &ndash; 700144.</p>
                <p style="margin-top:14px">Open the route in Google Maps from Baruipur Station Road, or call the
                    hospital if you need help finding the building.</p>
                <div class="sr-map-acts">
                    <a class="sr-btn sr-btn--blue" href="{DIR}" target="_blank" rel="noopener noreferrer"><i
                            class="fa-solid fa-diamond-turn-right" aria-hidden="true"></i> Get directions</a>
                    <a class="sr-btn" href="../our-network.html">Other centres
                        <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
                </div>
            </div>
            <div data-aos="fade-up" data-aos-delay="80">
                <iframe src="https://maps.google.com/maps?q=Advitya+Hospital,+Baruipur&amp;z=17&amp;output=embed"
                    loading="lazy" referrerpolicy="no-referrer-when-downgrade"
                    title="Map of Advitya Hospital Baruipur, Kulpi Road, Puratan Bazar"></iframe>
            </div>
        </div>
    </section>''')

    # 10. questions
    qs = "".join(f'''
                <details class="sr-q"{" open" if i == 0 else ""}>
                    <summary><h3>{q}</h3></summary>
                    <p>{ans}</p>
                </details>''' for i, (q, ans) in enumerate(FAQS))
    a(f'''
    <section class="sr-sec" id="faq" aria-labelledby="sr-faq-title" style="padding-top:0">
        <div class="sr-wrap">
            <span class="sr-kicker">Questions</span>
            <h2 class="sr-h2" id="sr-faq-title">Before you set out</h2>
            <div class="sr-faq" data-aos="fade-up">{qs}
            </div>
            <p class="sr-faq-foot">More answers on the <a href="../faqs.html">FAQs page</a>, and practical help
                under <a href="../patient-services.html">patient services</a>.</p>
        </div>
    </section>
''')
    return "\n".join(o) + "\n"


def main():
    t = open(loc.TEMPLATE, encoding="utf-8").read()
    head = t[:t.index('    <main id="main">')]
    tail = t[t.index('    </main>'):]

    # the shared form, pointed at this page
    m = re.search(r'[ \t]*<form class="hosp-form.*?</form>', t, re.S)
    if not m:
        sys.exit("template changed: appointment form not found")
    form = m.group(0).replace("hospital-in-subuddhipur.html", NAME)
    form = rep1('<input type="hidden" name="locality" value="Subuddhipur">',
                '<input type="hidden" name="locality" value="Baruipur Station Road">', form, "locality field")

    # head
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
                '"name": "Baruipur Station Road, Baruipur, West Bengal"', head, "areaServed")
    head = rep1('"name": "Hospital in Subuddhipur", "item"',
                '"name": "Hospital near Baruipur Station Road", "item"', head, "breadcrumb name")
    head = head.replace("hospital-in-subuddhipur.html", NAME)
    head = sub1(r'"mainEntity": \[.*?\n          \]', loc.faq_schema(FAQS), head, "FAQ schema")
    head = sub1(r'<link rel="stylesheet" href="\.\./css/locality\.css\?v=\d+">',
                '<link rel="stylesheet" href="../css/station-road.css?v=2">', head, "stylesheet link")
    head = rep1('<body class="hv-light alp-page has-mbar">', '<body class="hv-light sr-page has-mbar">', head, "body")

    page = head + main_html(form, None) + tail
    out = os.path.join(ROOT, "locations", NAME)
    open(out, "w", encoding="utf-8").write(page)
    print("built", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main()
