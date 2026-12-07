#!/usr/bin/env python3
"""Build the locality landing pages from tools/locality-template.html.

    python3 tools/build-locality-pages.py        (run from the site root)

The template is the Subuddhipur page as it stood before that page got its
own design (2026-12-04): it still names Subuddhipur, and every
"hospital-in-subuddhipur.html" in it becomes the built page's own file name.
When a shared stylesheet's ?v= changes, change it in the template too.
locations/hospital-in-subuddhipur.html is hand-built and never rewritten,
apart from its footer list. Every other page keeps the template's verified facts (address,
phone numbers, departments, facilities, doctors, form) and gets its own
title, description, hero, about, "why", location and FAQ copy.

Each page has one of seven care focuses, one of seven wording sets and its
own design (a combination of section layouts no other page has). Nothing
here states a distance or travel time, and nothing is claimed that the
Subuddhipur page does not already state.

The doctors section is not the template's: tools/locality_doctors.py
writes the same section (and links its stylesheet and script) on every
page, the hand-built ones included.

Re-run after editing the template: the 49 pages are regenerated, and the
"Available in location" footer list is refreshed on every page that has the
shared footer.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import locality_doctors as ld   # noqa: E402  the doctors section every page shares

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "tools", "locality-template.html")
SUBUDDHIPUR = os.path.join(ROOT, "locations", "hospital-in-subuddhipur.html")   # hand-built
PURATAN = os.path.join(ROOT, "locations", "hospital-in-puratan-bazar.html")     # hand-built
SITE = "https://advityahealthcares.com"

# ---------------------------------------------------------------- localities
GROUPS = [
    # the client's own list, in the client's order
    ("Main Areas in Baruipur", "Baruipur",
     ["Subuddhipur", "Puratan Bazar", "Kachari Bazar", "Khodar Bazar", "Madhya Kalyanpur",
      "Baruipur Station Road", "Beharapara", "Rabindranagar", "Madarat", "Dey Para", "Naskar Para",
      "Sardar Para", "Mondal Para", "Kayal Para", "Pal Para", "Muchi Para", "Doltala", "Segun Bagan",
      "Basudev Pally", "Biswas Para", "Sahapara Colony", "Gaji Para", "Dhoba Para", "Golpukur",
      "Khudiram Pally"]),
    ("Nearby Localities and Residential Areas", "the area around Baruipur",
     ["Mallikpur", "Hariharpur", "Champahati", "Solgohalia", "Naridana", "Panchghara", "Garia", "Petua",
      "Atghara", "Begampur", "Beliaghata", "Sasan", "Salipur", "Baikunthapur", "Khasmallik", "Kalikapur",
      "Maheshpur", "Chandipur", "Faridpur", "Mirpur", "Alampur", "Komarhat", "Shikharbali", "Betberia",
      "Belgachhi"]),
]


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


# Hand-built pages: their own file, layout and stylesheet. The generator never
# writes them; it only points the hub card at them. They go into `seen`, so the
# clean-up below leaves them alone.
CUSTOM = {
    "Puratan Bazar": dict(page="hospital-in-puratan-bazar.html", tag="Emergency & trauma",
                          link="Hospital in Puratan Bazar",
                          text="For patients from Puratan Bazar: 24&times;7 emergency line, trauma surgery "
                               "and an ICU with ventilator support."),
    "Garia": dict(page="hospital-in-garia.html", tag="Keyhole surgery", link="Hospital for Garia",
                  text="For patients from Garia: keyhole surgery for hernia, gallbladder, appendix and piles, "
                       "with ICU back-up."),
    "Baruipur Station Road": dict(page="hospital-near-baruipur-station-road.html", tag="Emergency & ICU",
                                  link="Hospital near Baruipur Station Road",
                                  text="For Baruipur Station Road: a 24&times;7 emergency line, ICU and NICU, "
                                       "and six surgical specialities."),
    "Khodar Bazar": dict(page="hospital-near-khodar-bazar.html", tag="Six specialities",
                         link="Hospital near Khodar Bazar",
                         text="For families in Khodar Bazar: six specialities, ICU and NICU, and a "
                              "24&times;7 emergency line."),
}


def page_name(name):
    return f"hospital-in-{slug(name)}.html"


# -------------------------------------------------------------------- focuses
# {X} = the locality, {R} = its wider area. Facts only from the template.
FOCUSES = [
    dict(
        key="emergency",
        h1="Emergency and trauma hospital",
        short="24x7 emergency line, trauma surgery and an ICU with ventilator support",
        lede="When someone in {X} needs urgent care, <b>Advitya Hospital Baruipur</b> answers its emergency "
             "line 24&times;7 &mdash; with trauma surgery, an emergency doctor on site at all hours and an ICU "
             "with ventilator support.",
        about_h2="Emergency and trauma care for {X}",
        about_lead="An emergency does not wait for OPD hours. Advitya Hospital Baruipur, on Kulpi Road at "
                   "Puratan Bazar in Subuddhipur, keeps its emergency line open 24&times;7 for patients from "
                   "{X} and the rest of {R}.",
        about_p="Trauma surgery and critical care is one of the hospital&rsquo;s six confirmed specialities. "
                "Behind it stand an ICU with ventilator support, a Neonatal ICU, an operation theatre for "
                "keyhole and open surgery, and ambulance services &mdash; call the hospital to arrange one.",
        why_h3="Trauma surgery and critical care",
        why_p="Surgical care for injuries and emergencies, with critical care support &mdash; one of the "
              "hospital&rsquo;s six confirmed specialities.",
        faq_q="What should I do in a medical emergency in {X}?",
        faq_a="Call the emergency line, <a href=\"tel:+919211221553\">+91 9211221553</a>, which is answered "
              "24&times;7. Ambulance services are available &mdash; call the hospital to arrange one. The "
              "hospital is at Kulpi Road, Puratan Bazar, Subuddhipur, Baruipur.",
    ),
    dict(
        key="gi",
        h1="GI and liver surgery hospital",
        short="surgical gastroenterology, liver and pancreatic surgery, 24x7 emergency",
        lede="For digestive, liver, pancreas and gallbladder conditions, patients from {X} can consult "
             "<b>Advitya Hospital Baruipur</b> &mdash; surgical gastroenterology led by Dr. Deeksha Kapoor, "
             "with endoscopy and an ICU on site.",
        about_h2="Digestive and liver surgery for patients from {X}",
        about_lead="Stomach, liver, pancreas and gallbladder problems often need a surgeon who treats them "
                   "every day. For families in {X}, in {R}, that surgeon is at Advitya Hospital Baruipur on "
                   "Kulpi Road, Subuddhipur.",
        about_p="Surgical gastroenterology and GI, liver and pancreatic surgery are led by Dr. Deeksha Kapoor "
                "&mdash; DNB (Surgical Gastroenterology), National Gold Medalist, with a fellowship in HPB "
                "surgical oncology at Tata Memorial Hospital, Mumbai. Endoscopy, colonoscopy and ERCP are "
                "done at the same hospital.",
        why_h3="Liver, pancreas and gallbladder surgery",
        why_p="GI, liver and pancreatic surgery is a confirmed department, run by the same group as the "
              "PancreaCare centre of excellence.",
        faq_q="Can patients from {X} see a GI surgeon at the hospital?",
        faq_a="Yes. Surgical gastroenterology and GI, liver and pancreatic surgery are led by Dr. Deeksha "
              "Kapoor, DNB (Surgical Gastroenterology), National Gold Medalist. Book through the "
              "<a href=\"#appointment\">form on this page</a> or call "
              "<a href=\"tel:+919211221552\">+91 9211221552</a>.",
    ),
    dict(
        key="lap",
        h1="Laparoscopic surgery hospital",
        short="keyhole surgery for hernia, gallbladder, appendix and piles, with ICU back-up",
        lede="Hernia, gallbladder, appendix, piles and fistula &mdash; common surgical conditions that "
             "<b>Advitya Hospital Baruipur</b> treats by keyhole surgery where it is suitable, for patients "
             "from {X}.",
        about_h2="Keyhole surgery for families in {X}",
        about_lead="Most people who need a hernia, gallbladder or appendix operation want to know two things: "
                   "who will operate, and whether it can be keyhole. Patients from {X}, in {R}, can ask both at "
                   "Advitya Hospital Baruipur on Kulpi Road, Subuddhipur.",
        about_p="General and laparoscopic surgery is a confirmed department, with Dr. Agniva Mukhopadhyay and "
                "Dr. Ratan Naskar as senior consultants. The operation theatre is equipped for laparoscopic "
                "(keyhole) and open procedures, and an ICU with ventilator support is in the same building.",
        why_h3="Hernia, gallbladder, appendix and piles care",
        why_p="Common surgical conditions, treated by keyhole surgery where it is suitable, under Dr. Agniva "
              "Mukhopadhyay and Dr. Ratan Naskar.",
        faq_q="Is keyhole (laparoscopic) surgery available for patients from {X}?",
        faq_a="Yes. The operation theatre is equipped for laparoscopic and open procedures. Hernia, "
              "gallbladder, appendix, and piles and fistula conditions are treated in general and "
              "laparoscopic surgery; your surgeon will advise whether keyhole surgery is suitable for you.",
    ),
    dict(
        key="uro",
        h1="Urology and surgery hospital",
        short="urology and andrology, laparoscopic surgery, 24x7 emergency and ICU",
        lede="Urinary tract conditions and men&rsquo;s health need a specialist. Patients from {X} can see a "
             "urologist and andrologist at <b>Advitya Hospital Baruipur</b>, alongside five other confirmed "
             "specialities.",
        about_h2="Urology and specialist surgery for {X}",
        about_lead="Urinary tract conditions are common and treatable, and easier to deal with when a urologist "
                   "is involved from the start. For {X} and the rest of {R}, Advitya Hospital Baruipur on Kulpi "
                   "Road, Subuddhipur, has a urology and andrology department.",
        about_p="The department is under Dr. Prabir Basu, urologist, urological surgeon and andrologist "
                "&mdash; MBBS, MS (General Surgery), DNB (Urology / Genito-Urinary Surgery). Diagnostic labs, "
                "X-ray and ECG are on site, so tests and the consultation happen at one address.",
        why_h3="A urologist and andrologist",
        why_p="Urology and andrology under Dr. Prabir Basu &mdash; MBBS, MS (General Surgery), DNB (Urology / "
              "Genito-Urinary Surgery).",
        faq_q="Is there a urologist for patients from {X}?",
        faq_a="Yes. Urology and andrology is a confirmed department at Advitya Hospital Baruipur, under "
              "Dr. Prabir Basu, urologist, urological surgeon and andrologist. OPD is by appointment.",
    ),
    dict(
        key="icu",
        h1="Hospital with ICU and NICU",
        short="ICU with ventilator support, Neonatal ICU, 24x7 emergency doctor",
        lede="Critical illness needs a ventilator, a monitored bed and a doctor at any hour. "
             "<b>Advitya Hospital Baruipur</b> has an ICU with ventilator support and a Neonatal ICU, for "
             "patients from {X}.",
        about_h2="Critical care, ICU and NICU for {X}",
        about_lead="When a patient is seriously ill, the questions are simple: is there an ICU bed, a "
                   "ventilator, a doctor on site? For families in {X}, in {R}, Advitya Hospital Baruipur on "
                   "Kulpi Road, Subuddhipur, has an ICU with critical care and ventilator support.",
        about_p="There is also a Neonatal ICU for newborns who need intensive care, and an emergency doctor on "
                "site 24&times;7. Details of rooms and wards will be published once they are confirmed "
                "&mdash; call the hospital to ask about a bed.",
        why_h3="An emergency doctor at all hours",
        why_p="An emergency doctor is on site 24&times;7, and an interventional radiologist is part of the "
              "hospital&rsquo;s team.",
        faq_q="Does the hospital have a Neonatal ICU?",
        faq_a="Yes. Alongside the ICU with critical care and ventilator support, there is a Neonatal ICU for "
              "newborns who need intensive care.",
        drop="icu",
    ),
    dict(
        key="cancer",
        h1="GI cancer surgery hospital",
        short="GI cancer surgery planned after staging, with ICU and 24x7 emergency",
        lede="Cancers of the digestive system are operated on at <b>Advitya Hospital Baruipur</b> after "
             "staging and a review of your reports &mdash; patients from {X} can send scans ahead on WhatsApp.",
        about_h2="GI cancer surgery for patients from {X}",
        about_lead="A cancer diagnosis brings a lot of travel between tests, opinions and treatment. For "
                   "patients from {X}, in {R}, GI cancer surgery is a confirmed department at Advitya Hospital "
                   "Baruipur on Kulpi Road, Subuddhipur.",
        about_p="Surgery for cancers of the digestive system is planned after staging and a review of your "
                "reports, under Dr. Deeksha Kapoor, who holds a fellowship in HPB surgical oncology from Tata "
                "Memorial Hospital, Mumbai. Dr. Suman Meyur, specialist consultant in medical oncology, also "
                "sees patients at the hospital.",
        why_h3="GI cancer surgery, planned after staging",
        why_p="Surgery for cancers of the digestive system, planned after staging and a review of your "
              "reports. A medical oncology consultant also sees patients at the hospital.",
        faq_q="Is GI cancer surgery available for patients from {X}?",
        faq_a="Yes. GI cancer surgery is a confirmed department. Surgery is planned after staging and a review "
              "of your reports, so send your scans and pathology reports on WhatsApp to "
              "<a href=\"https://wa.me/919211221551\" target=\"_blank\" rel=\"noopener noreferrer\">+91 "
              "9211221551</a> before you travel.",
    ),
    dict(
        key="diag",
        h1="Multispeciality hospital",
        short="six specialities, endoscopy, labs, X-ray and ECG, ICU and 24x7 emergency",
        lede="Tests, a specialist&rsquo;s opinion and treatment at one address: <b>Advitya Hospital "
             "Baruipur</b> has diagnostic labs, X-ray, ECG and endoscopy alongside six confirmed "
             "specialities, for patients from {X}.",
        about_h2="Tests and specialists under one roof, for {X}",
        about_lead="Going to one place for a test and another for the doctor costs time. Patients from {X}, in "
                   "{R}, can have both at Advitya Hospital Baruipur on Kulpi Road, Subuddhipur.",
        about_p="The hospital has labs for all diagnostic blood tests, X-ray and ECG, with endoscopy, "
                "colonoscopy and ERCP. Pain management, a dietician, physiotherapy and ambulance services are "
                "listed among its support services.",
        why_h3="Endoscopy, colonoscopy and ERCP",
        why_p="Scope procedures for the digestive tract, at the same hospital that treats what they find.",
        faq_q="Which tests and scopes can be done at the hospital?",
        faq_a="Labs for all diagnostic blood tests, X-ray and ECG, with endoscopy, colonoscopy and ERCP. Call "
              "<a href=\"tel:+919211221552\">+91 9211221552</a> to check what your test needs before you come "
              "from {X}.",
    ),
]

# ------------------------------------------------------------- wording sets
PILL = [
    "Advitya Hospital Baruipur &middot; for {X}",
    "Welcoming patients from {X}",
    "Care for families in {X}",
    "Specialist care for {X}",
    "A hospital for {X} families",
    "{X} &middot; Advitya Hospital Baruipur",
    "For patients travelling from {X}",
]
EYEBROW = ["Care for {X}", "For {X} families", "Patients from {X}", "{X} and Advitya", "Serving {X}",
           "For {X}", "{X} patients"]
WHY_H2 = [
    "Why choose Advitya Hospital Baruipur from {X}",
    "What Advitya Hospital offers families in {X}",
    "Six reasons to consider Advitya Hospital from {X}",
    "What {X} patients can count on at Advitya Hospital",
    "Why Advitya Hospital Baruipur for {X}",
    "What to expect when you come from {X}",
    "Advitya Hospital Baruipur, for {X} families",
]
WHY_SUB = [
    "What families in {X} can count on at the hospital on Kulpi Road, Subuddhipur &mdash; each point a "
    "facility or service the hospital has confirmed.",
    "Nothing below is a promise for later: each point is a facility or service already confirmed at the "
    "hospital on Kulpi Road, Subuddhipur.",
    "For anyone in {X} comparing hospitals, these are the confirmed facilities and services at Advitya "
    "Hospital Baruipur.",
    "A short, factual list for patients from {X}: every point is confirmed by the hospital.",
    "Before you travel from {X}, here is what the hospital on Kulpi Road has in place &mdash; all of it "
    "confirmed.",
    "Six confirmed facts about Advitya Hospital Baruipur, for families in {X} deciding where to go.",
    "The essentials for patients from {X} &mdash; emergency cover, critical care, surgery and tests, each "
    "confirmed by the hospital.",
]
LOC_H2 = [
    "Reaching the hospital from {X}",
    "Directions from {X} to Kulpi Road",
    "Find Advitya Hospital Baruipur from {X}",
    "Where the hospital is, for {X} visitors",
    "From {X} to Puratan Bazar, Kulpi Road",
    "Getting to the hospital from {X}",
    "The route from {X} to Advitya Hospital",
]
LOC_SUB = [
    "The hospital is at Puratan Bazar on Kulpi Road, in Subuddhipur, Baruipur. Open the map and Google Maps "
    "will plan the route from {X}.",
    "Advitya Hospital Baruipur is on Kulpi Road at Puratan Bazar, Subuddhipur. Tap Get Directions for the "
    "route from where you are in {X}.",
    "You will find the hospital at Puratan Bazar, Kulpi Road, Subuddhipur (PIN 700144). The map opens "
    "directions from {X}.",
    "The address is Kulpi Road, Puratan Bazar, Subuddhipur, Baruipur. Use the map for live directions from "
    "{X}, or call the hospital for help finding it.",
    "Coming from {X}? The hospital is on Kulpi Road at Puratan Bazar in Subuddhipur &mdash; open the map for "
    "the route.",
    "The hospital stands on Kulpi Road at Puratan Bazar, Subuddhipur, Baruipur. Get Directions opens the "
    "route from {X} in Google Maps.",
    "Kulpi Road, Puratan Bazar, Subuddhipur is the address to look for. The map below gives directions from "
    "{X}.",
]
FAQ_SUB = [
    "Common questions from patients in {X} about visiting Advitya Hospital Baruipur.",
    "What families in {X} usually ask before a first visit to Advitya Hospital Baruipur.",
    "Answers for patients coming to Advitya Hospital Baruipur from {X}.",
    "Planning a visit from {X}? These are the questions the hospital hears most.",
    "Booking, emergencies, documents and insurance &mdash; answered for patients from {X}.",
    "The practical questions, answered for anyone travelling from {X} to the hospital.",
    "Before you set out from {X}, the answers most patients look for.",
]
Q1 = [
    "Which hospital can patients from {X} visit for specialist care?",
    "Is Advitya Hospital Baruipur open to patients from {X}?",
    "Where is the hospital for patients coming from {X}?",
    "Can families in {X} get treatment at Advitya Hospital Baruipur?",
    "Which multispeciality hospital serves patients from {X}?",
    "Do patients from {X} come to Advitya Hospital Baruipur?",
    "Where should patients from {X} go for surgery and emergency care?",
]
A1 = [
    "Advitya Hospital Baruipur welcomes patients from {X}. It is at Kulpi Road, Puratan Bazar, Subuddhipur, "
    "Baruipur, South 24 Parganas, West Bengal &ndash; 700144, and is a multispeciality hospital run by "
    "Advitya Healthcares Pvt Ltd.",
    "Yes. Advitya Hospital Baruipur, a multispeciality hospital run by Advitya Healthcares Pvt Ltd, welcomes "
    "patients from {X}. The address is Kulpi Road, Puratan Bazar, Subuddhipur, Baruipur, South 24 Parganas, "
    "West Bengal &ndash; 700144.",
    "The hospital is at Kulpi Road, Puratan Bazar, Subuddhipur, Baruipur, South 24 Parganas, West Bengal "
    "&ndash; 700144. Patients from {X} are welcome; it is a multispeciality hospital run by Advitya "
    "Healthcares Pvt Ltd.",
]

# the standing questions: (key, question, answer)
COMMON = [
    ("reach", "How do I reach the hospital from {X}?",
     "The hospital is on Kulpi Road at Puratan Bazar, Subuddhipur, Baruipur. Use the Get Directions button "
     "in the <a href=\"#location\">location section</a> to open the route from {X} in Google Maps, or call "
     "<a href=\"tel:+919211221552\">+91 9211221552</a> for help finding it."),
    ("emg", "Does the hospital have 24&times;7 emergency care?",
     "Yes. Emergency cover is available 24&times;7. For a medical emergency call "
     "<a href=\"tel:+919211221553\">+91 9211221553</a>, or the hospital on "
     "<a href=\"tel:+919211221552\">+91 9211221552</a>. Ambulance services are available &mdash; call the "
     "hospital."),
    ("book", "How do I book an appointment?",
     "Call <a href=\"tel:+919211221552\">+91 9211221552</a>, send a WhatsApp message to "
     "<a href=\"https://wa.me/919211221551\" target=\"_blank\" rel=\"noopener noreferrer\">+91 9211221551</a>, "
     "or fill in the <a href=\"#appointment\">appointment form</a> on this page. The hospital team will call "
     "you to confirm the date and time."),
    ("opd", "What are the OPD days and timings?",
     "OPD is by appointment. For most doctors the OPD schedule is not fixed: choose a preferred date and the "
     "hospital will confirm availability when it calls you. Schedules are published on the "
     "<a href=\"../opd-schedule.html\">OPD Schedule</a> page once confirmed."),
    ("depts", "Which departments and specialities are available?",
     "Surgical gastroenterology; GI, liver and pancreatic surgery; GI cancer surgery; general and "
     "laparoscopic surgery; urology and andrology; and trauma surgery and critical care. The hospital also "
     "lists gynaecology, orthopaedics, paediatrics, internal medicine, neurology and cardiology among its "
     "specialist services."),
    ("icu", "Is there an ICU at the hospital?",
     "Yes. There is an ICU with critical care and ventilator support, and a Neonatal ICU."),
    ("docs", "What documents should I bring for admission?",
     "A government photo ID of the patient, such as an Aadhaar card or a Voter ID card. Any previous medical "
     "reports and prescriptions are also helpful."),
    ("cashless", "Is cashless treatment available with health insurance?",
     "Cashless treatment is possible only when your insurance company or TPA is accepted by the hospital. "
     "The list of accepted companies and TPA partners will be published once confirmed. To check yours, call "
     "<a href=\"tel:+919211221552\">+91 9211221552</a>."),
    ("reports", "Can I send my reports before I visit?",
     "Yes. Send your reports on WhatsApp to "
     "<a href=\"https://wa.me/919211221551\" target=\"_blank\" rel=\"noopener noreferrer\">+91 9211221551</a>, "
     "and mention them in the <a href=\"#appointment\">appointment form</a>."),
]

# the five standing "why" points that follow the focus point: (title, text)
REASONS = [
    ("Emergency cover, 24&times;7",
     "Call <a href=\"tel:+919211221553\">+91 9211221553</a> at any hour. Ambulance services are available "
     "&mdash; call the hospital."),
    ("ICU with ventilator support",
     "An ICU with critical care and ventilator support, and a Neonatal ICU for newborns who need it."),
    ("Keyhole and open surgery",
     "An operation theatre equipped for laparoscopic (keyhole) and open procedures."),
    ("Specialist-led surgical care",
     "Surgical gastroenterology under Dr. Deeksha Kapoor &mdash; DNB (Surgical Gastroenterology), National "
     "Gold Medalist, with a fellowship in HPB surgical oncology at Tata Memorial Hospital, Mumbai."),
    ("Diagnostics under one roof",
     "Labs for all diagnostic blood tests, X-ray and ECG, with endoscopy, colonoscopy and ERCP."),
]


# section headings: a second wording set, picked independently of the first
DEPT_H2 = ["Six specialities, confirmed at the hospital", "Departments open to patients from {X}",
           "The specialities you can consult", "Surgical and specialist departments",
           "Six departments, one hospital", "Which department do you need?",
           "Specialist departments for {X} families"]
FAC_H2 = ["Equipped for emergencies, surgery and recovery", "What the hospital has on site",
          "ICU, operation theatre and diagnostics", "Facilities behind every department",
          "From the emergency line to recovery", "Critical care, surgery and tests in one building",
          "The facilities patients from {X} can use"]
DOC_H2 = ["Doctors at Advitya Hospital Baruipur", "Meet the consultants",
          "Specialists who see patients from {X}", "The doctors you can book",
          "Consultants at the hospital", "Your specialists at Advitya Hospital",
          "Senior consultants, by appointment"]
FAQ_H2 = ["Questions before you visit", "Common questions from {X}", "Good to know before you come",
          "Patient questions, answered", "Before your first visit", "Planning your visit from {X}",
          "Answers for patients and families"]
BOOK_SUB = [
    "Outstation patients: send your scans and pathology before you travel, and a consultant will read them "
    "first.",
    "Tell us what you need and the hospital team will call you to confirm the date and time.",
    "Booking from {X}? Fill in the form and the hospital will call back to confirm your appointment.",
    "Choose a department and a preferred date; the hospital confirms availability by phone.",
]

# ------------------------------------------------------------------- designs
# One option per slot; the page's <body> gets the classes and its sections
# are put in the chosen order. css/locality.css holds the variant styles.
SLOTS = [
    ("hero", ["", "alp-hA", "alp-hB", "alp-hC"]),
    ("about", ["", "alp-aA"]),
    ("dept", ["", "alp-dA", "alp-dB"]),
    ("fac", ["", "alp-fA"]),
    ("why", ["", "alp-wA", "alp-wB"]),
    ("docs", ["", "alp-cA"]),
    ("faq", ["", "alp-qA"]),
    ("tone", ["", "alp-tA", "alp-tB"]),
]
ORDERS = [
    ["departments", "facilities", "why-advitya", "doctors", "location", "faq"],
    ["why-advitya", "departments", "doctors", "facilities", "faq", "location"],
    ["doctors", "departments", "why-advitya", "facilities", "location", "faq"],
    ["departments", "doctors", "facilities", "why-advitya", "faq", "location"],
    ["facilities", "why-advitya", "departments", "doctors", "location", "faq"],
]


def designs(n):
    """n distinct designs. Hero and section order cycle so neighbours in the
    list never look alike; the other slots come from a fixed-seed shuffle."""
    import random
    rng = random.Random(20261203)
    out, seen = [], set()
    for i in range(n):
        while True:
            d = {"hero": SLOTS[0][1][i % 4], "order": (i // 4) % len(ORDERS)}
            for slot, opts in SLOTS[1:]:
                d[slot] = rng.choice(opts)
            key = tuple(sorted(d.items()))
            if key not in seen:
                seen.add(key)
                out.append(d)
                break
    return out


def apply_design(t, d):
    classes = " ".join(c for slot, c in d.items() if slot != "order" and c)
    t = rep1('<body class="hv-light alp-page has-mbar">',
             f'<body class="hv-light alp-page has-mbar{" " + classes if classes else ""}">', t, "body tag")

    a = t.index("    <!-- ===================== 3. departments")
    b = t.index("    <!-- ===================== 9. appointment")
    blocks = {}
    for part in re.split(r"(?=    <!-- ===================== \d\. )", t[a:b]):
        m = re.search(r'<section class="[^"]*" id="([a-z-]+)"', part)
        if m:
            blocks[m.group(1)] = part
    order = ORDERS[d["order"]]
    assert sorted(blocks) == sorted(order), blocks.keys()

    # tinted and plain sections alternate again in the new order
    out, prev = [], "plain"
    for sid in order:
        part = blocks[sid].replace(" alp-sec--blush", "", 1)
        dark = sid == "facilities" and not d["fac"]
        if dark:
            prev = "dark"
        elif prev == "tint":
            prev = "plain"
        else:
            part = part.replace('<section class="alp-sec', '<section class="alp-sec alp-sec--blush', 1)
            prev = "tint"
        out.append(part)
    return t[:a] + "".join(out) + t[b:]


# -------------------------------------------------------------------- helpers
def plain(text):
    """Visible HTML -> the plain sentence the FAQ schema carries."""
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).replace("×", "x").replace("—", "-").replace("–", "-")
    return re.sub(r"\s+", " ", text).strip()


def sub1(pattern, repl, text, what, flags=re.S):
    out, n = re.subn(pattern, lambda m: repl, text, count=1, flags=flags)
    if n != 1:
        sys.exit(f"template changed: could not find {what}")
    return out


def rep1(old, new, text, what):
    if text.count(old) != 1:
        sys.exit(f"template changed: expected one '{what}', found {text.count(old)}")
    return text.replace(old, new)


def faq_items(X, focus, v):
    fx = lambda s: s.replace("{X}", X)
    items = [(fx(Q1[v]), fx(A1[v % len(A1)])), (fx(focus["faq_q"]), fx(focus["faq_a"]))]
    rest = [c for c in COMMON if c[0] != focus.get("drop")]
    head, tail = rest[:1], rest[1:]                 # "how do I reach" stays third
    k = v % len(tail)
    for _, q, a in head + tail[k:] + tail[:k]:
        items.append((fx(q), fx(a)))
    return items


def faq_html(items):
    out = ['            <div class="alp-qs" data-aos="fade-up" data-aos-delay="80">']
    for i, (q, a) in enumerate(items):
        out += [
            f'                <details class="alp-q"{" open" if i == 0 else ""}>',
            f'                    <summary><h3>{q}</h3><span class="alp-q-ic" aria-hidden="true"></span></summary>',
            f'                    <p>{a}</p>',
            '                </details>',
        ]
    out.append('            </div>')
    return "\n".join(out)


def faq_schema(items):
    rows = []
    for q, a in items:
        rows.append(
            '            {\n'
            '              "@type": "Question",\n'
            f'              "name": {json.dumps(plain(q), ensure_ascii=False)},\n'
            '              "acceptedAnswer": { "@type": "Answer", "text": '
            f'{json.dumps(plain(a), ensure_ascii=False)} }}\n'
            '            }')
    return '"mainEntity": [\n' + ",\n".join(rows) + '\n          ]'


def reasons_html(focus, v):
    k = v % len(REASONS)
    rows = [(focus["why_h3"], focus["why_p"])] + REASONS[k:] + REASONS[:k]
    out = ['            <ol class="alp-reasons">']
    for i, (h, p) in enumerate(rows, 1):
        out += [
            '                <li data-aos="fade-up">',
            f'                    <span class="alp-rn" aria-hidden="true">{i:02d}</span>',
            '                    <div>',
            f'                        <h3>{h}</h3>',
            f'                        <p>{p}</p>',
            '                    </div>',
            '                </li>',
        ]
    out.append('            </ol>')
    return "\n".join(out)


# ------------------------------------------------------------ footer link
# One "Available in location" link in the footer's Reach Us column; it opens
# the hub page (locations/index.html), which lists every locality as a card.
AREAS_START = "<!-- areas:start (tools/build-locality-pages.py) -->"
AREAS_END = "<!-- areas:end -->"
OLD_LI = re.compile(
    r'\n[ \t]*<li><i class="fa-solid fa-map-location-dot"></i>\s*<span>(?:(?!</li>).)*?Available in location.*?</li>', re.S)
OLD_BLOCK = re.compile(r"[ \t]*" + re.escape(AREAS_START) + r".*?" + re.escape(AREAS_END) + r"\n", re.S)
KHUNTI_LI = re.compile(r'(<li><i class="fa-solid fa-location-dot"></i>\s*<span><a href="[^"]*our-network\.html">Khunti alliance centre.*?</li>)', re.S)


def with_areas(text, prefix, current=False):
    """prefix: path from the page to locations/ ('' inside it, 'locations/' at the root)."""
    text = OLD_LI.sub("", text)
    text = OLD_BLOCK.sub("", text)
    cur = ' aria-current="page"' if current else ""
    li = ('\n                        <li><i class="fa-solid fa-map-location-dot"></i>\n'
          f'                            <span><a href="{prefix}index.html"{cur}><b>Available in location</b></a></span>\n'
          '                        </li>')
    text, n = KHUNTI_LI.subn(lambda m: m.group(1) + li, text, count=1)
    return text if n == 1 else None


# ------------------------------------------------------------------ hub page
def hub(template, cards):
    """locations/index.html: the template's head, header and footer around a
    grid of cards, one per locality, in the site's own .co-card style."""
    head = template[:template.index('    <main id="main">')]
    tail = template[template.index('    </main>'):]
    title = "Available Locations | Advitya Hospital Baruipur"
    desc = ("Localities served by Advitya Hospital Baruipur, Kulpi Road, Subuddhipur: Baruipur, Sonarpur, "
            "Garia, South Kolkata and South 24 Parganas. Find the page for your area.")
    head = head.replace("Hospital in Subuddhipur, Baruipur | Advitya Hospital Baruipur", title)
    for pat, what in ((r'(<meta name="description" content=")[^"]*', "meta description"),
                      (r'(<meta property="og:description" content=")[^"]*', "og description"),
                      (r'(<meta name="twitter:description" content=")[^"]*', "twitter description")):
        m = re.search(pat, head)
        if not m:
            sys.exit(f"template changed: could not find {what}")
        head = head[:m.start()] + m.group(1) + html.escape(desc) + head[m.end():]
    url = f"{SITE}/locations/index.html"
    head = head.replace(f"{SITE}/locations/hospital-in-subuddhipur.html", url)
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "CollectionPage", "@id": url, "url": url, "name": title, "description": desc,
             "inLanguage": "en-IN"},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Available in location", "item": url}]},
            {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i, "name": c["name"], "url": f"{SITE}/locations/{c['page']}"}
                for i, c in enumerate(cards, 1)]},
        ],
    }
    head = sub1(r'<script type="application/ld\+json">.*?</script>',
                '<script type="application/ld+json">\n' + json.dumps(schema, indent=2, ensure_ascii=False)
                + '\n    </script>', head, "schema block")
    # no form on this page
    tail = re.sub(r'[ \t]*<script[^>]*src="\.\./js/(?:appointment-form|crm-config|crm-lead)\.js[^>]*></script>\n', "", tail)
    tail = tail.replace('href="#appointment"', 'href="hospital-in-subuddhipur.html#appointment"')

    head = rep1('<body class="hv-light alp-page has-mbar">',
                '<body class="hv-light alp-page has-mbar alp-hub-page">', head, "body tag")
    # no hero: a short title bar, then the cards
    out = ['    <main id="main">', '',
           '    <section class="alp-hub-top" aria-labelledby="alp-title">',
           '        <div class="container">',
           '            <h1 class="alp-h2" id="alp-title">Available in <span>your location</span></h1>',
           '            <form class="alp-hub-search" role="search" onsubmit="return false">',
           '                <label class="visually-hidden" for="alpHubQ">Search your area</label>',
           '                <i class="fa-solid fa-magnifying-glass" aria-hidden="true"></i>',
           '                <input type="search" id="alpHubQ" placeholder="Search your area, e.g. Puratan Bazar"',
           '                    autocomplete="off">',
           '            </form>',
           '            <p class="alp-hub-count" id="alpHubCount" aria-live="polite"></p>',
           '        </div>',
           '    </section>', '']
    for gi, (label, _, names) in enumerate(GROUPS):
        tint = " alp-sec--blush" if gi % 2 == 0 else ""
        out += [f'    <section class="alp-sec{tint} alp-hub" aria-labelledby="alp-hub-{gi}">',
                '        <div class="container">',
                '            <div class="alp-head" data-aos="fade-up">',
                f'                <span class="alp-eyebrow">{len(names)} localities</span>',
                f'                <h2 class="alp-h2" id="alp-hub-{gi}">{html.escape(label)}</h2>',
                '            </div>',
                '            <div class="alp-hub-grid">']
        for c in (c for c in cards if c["name"] in names):
            home = " is-home" if c.get("home") else ""
            out += [f'                <article class="co-card is-owned{home}" data-aos="fade-up">',
                    f'                    <span class="co-tag co-tag-owned">{html.escape(c["tag"])}</span>',
                    '                    <span class="alp-hub-pin" aria-hidden="true"><i class="fa-solid fa-location-dot"></i></span>',
                    f'                    <h3>{html.escape(c["name"])}</h3>',
                    f'                    <p>{c["text"]}</p>',
                    f'                    <a href="{c["page"]}" class="hv-textlink">{html.escape(c["link"])}</a>',
                    '                </article>']
        out += ['            </div>', '        </div>', '    </section>', '']
    return head + "\n".join(out) + tail


# ----------------------------------------------------------------- one page
# ============================================================ second layout
# The "sr" layout (css/station-road.css + css/locality-skins.css): a wholly
# different page from the template's, re-skinned per page by palette, shape
# and layout classes on <body>.
SR_SLOTS = [
    ("hero", ["", "sr-hx1", "sr-hx2"]),
    ("spec", ["", "sr-sp1"]),
    ("fac", ["", "sr-fc1"]),
    ("docs", ["", "sr-dc1"]),
    ("lead", ["", "sr-ld1"]),
    ("why", ["", "sr-wy1"]),
    ("book", ["", "sr-bk1"]),
]
SR_PALETTES = ["", "sr-p2", "sr-p3", "sr-p4", "sr-p5", "sr-p6", "sr-p7", "sr-p8"]
SR_SHAPES = ["", "sr-s1", "sr-s2"]
SR_ORDERS = [
    ["about", "specialities", "facilities", "doctors", "why", "appointment", "location", "faq"],
    ["about", "doctors", "specialities", "why", "facilities", "appointment", "faq", "location"],
    ["specialities", "about", "why", "doctors", "facilities", "location", "appointment", "faq"],
    ["about", "facilities", "specialities", "doctors", "appointment", "why", "faq", "location"],
]
SR_SPECS = [
    ("gastro", "Surgical Gastroenterology", "Surgical care for conditions of the digestive system.",
     "Dr. Deeksha Kapoor",
     [("Gallbladder surgery", "gallbladder-surgery"), ("Appendix surgery", "appendix-surgery"),
      ("Piles and fistula care", "piles-fistula-care")]),
    ("liver", "GI, Liver and Pancreatic Surgery", "Surgery of the liver, pancreas and gallbladder.",
     "Dr. Deeksha Kapoor",
     [("Pancreatic and liver surgery", "pancreatic-liver-surgery"), ("Gallbladder surgery", "gallbladder-surgery")]),
    ("cancer", "GI Cancer Surgery",
     "Surgery for cancers of the digestive system, planned after staging and a review of your reports.",
     "Dr. Deeksha Kapoor", [("GI cancer surgery", "gi-cancer-surgery")]),
    ("keyhole", "General and Laparoscopic Surgery",
     "Common surgical conditions, treated by keyhole (laparoscopic) surgery where it is suitable.",
     "Dr. Agniva Mukhopadhyay",
     [("Hernia surgery", "hernia-surgery"), ("Gallbladder surgery", "gallbladder-surgery"),
      ("Appendix surgery", "appendix-surgery"), ("Piles and fistula care", "piles-fistula-care")]),
    ("urology", "Urology and Andrology", "Care for urinary tract conditions and men&rsquo;s health.",
     "Dr. Prabir Basu", [("Urological treatment", "urological-treatment")]),
    ("trauma", "Trauma Surgery and Critical Care",
     "Surgical care for injuries and emergencies, with critical care support.", None,
     [("Trauma care", "trauma-care")]),
]
SR_DOCTORS = [
    ("Dr. Agniva Mukhopadhyay", "agniva-mukhopadhyay", "Senior Consultant &mdash; General Surgery",
     "MBBS, DNB (General Surgery), MCh", "General and Laparoscopic Surgery"),
    ("Dr. Ratan Naskar", "ratan-naskar", "Senior Consultant &mdash; General Surgery", "MBBS, MS (General Surgery)",
     "General and Laparoscopic Surgery"),
    ("Dr. Prabir Basu", "prabir-basu", "Urologist, Urological Surgeon and Andrologist",
     "MBBS, MS (General Surgery), DNB (Urology / Genito-Urinary Surgery)", "Urology and Andrology"),
    ("Dr. Suman Meyur", "suman-meyur", "Specialist Consultant &mdash; Medical Oncology", "MBBS, MD (Oncology)",
     "Medical Oncology"),
    ("Dr. Alapan Halder", "alapan-halder", "Obstetrician, Gynaecologist and Laparoscopic Surgeon",
     "MBBS (Hons), MS (Obstetrics and Gynaecology), DNB, FMAS", "Gynaecology"),
]
SR_DIR = "https://www.google.com/maps/dir/?api=1&amp;destination=22.3470699%2C88.4400202"


def sr_designs(n):
    """n distinct "sr" designs: the palette cycles so neighbours differ."""
    import random
    rng = random.Random(4250)
    out, seen = [], set()
    for k in range(n):
        while True:
            d = {"engine": "sr", "palette": SR_PALETTES[k % 8], "shape": SR_SHAPES[(k // 8 + k) % 3],
                 "order": rng.randrange(len(SR_ORDERS))}
            for slot, opts in SR_SLOTS:
                d[slot] = rng.choice(opts)
            key = tuple(sorted(d.items()))
            if key not in seen:
                seen.add(key)
                out.append(d)
                break
    return out


def sr_page(t, c):
    """Swap the template's <main> for the "sr" layout. c carries the page's copy."""
    d = c["design"]
    head = t[:t.index('    <main id="main">')]
    tail = t[t.index('    </main>'):]
    # the appointment section is the template's own, on every page
    m = re.search(r'[ \t]*<section class="alp-sec alp-appt" id="appointment".*?</section>\n', t, re.S)
    if not m:
        sys.exit("template changed: appointment section not found")
    appt = m.group(0)

    # locality.css stays for the appointment section; the "sr" layout follows
    link = re.search(r'<link rel="stylesheet" href="\.\./css/locality\.css\?v=\d+">', head)
    if not link:
        sys.exit("template changed: stylesheet link not found")
    head = (head[:link.end()] + '\n    <link rel="stylesheet" href="../css/station-road.css?v=14">'
            '\n    <link rel="stylesheet" href="../css/locality-skins.css?v=8">' + head[link.end():])
    classes = " ".join(v for k, v in d.items() if k not in ("engine", "order") and v)
    head = rep1('<body class="hv-light alp-page has-mbar">',
                f'<body class="hv-light sr-page sr-gen{" " + classes if classes else ""} has-mbar">', head, "body tag")

    X = c["X"]
    sec = {}
    sec["about"] = f"""
    <section class="sr-sec sr-w" id="about" aria-labelledby="sr-about-title">
        <div class="sr-wrap sr-intro">
            <figure class="sr-intro-photo" data-aos="fade-up">
                <img src="../images/locality/advitya-hospital-baruipur.webp" width="720" height="1280"
                    alt="Advitya Hospital Baruipur signboard listing its services and facilities" loading="lazy">
                <figcaption>Kulpi Road, Puratan Bazar</figcaption>
            </figure>
            <div data-aos="fade-up" data-aos-delay="80">
                <span class="sr-kicker">{c["eyebrow"]}</span>
                <h2 class="sr-h2" id="sr-about-title">{c["about_h2"]}</h2>
                <p class="sr-lead">{c["about_lead"]}</p>
                <p>{c["about_p"]}</p>
                <p>The hospital is run by <a href="../advitya-healthcares.html">Advitya Healthcares Pvt Ltd</a>,
                    which also runs the <a href="../pancrea-care.html">PancreaCare centre of excellence</a> for
                    pancreatic, liver and GI surgery.</p>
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
    </section>
"""
    rows = []
    for n, (k, name, text, doc, tx) in enumerate(SR_SPECS, 1):
        links = "".join(f'<a href="../treatment-{s}.html">{label}</a>' for label, s in tx)
        who = (f'<i class="fa-solid fa-user-doctor" aria-hidden="true"></i>{doc}' if doc else
               '<i class="fa-solid fa-phone-volume" aria-hidden="true"></i>Emergency '
               '<a href="tel:+919211221553">+91 9211221553</a>')
        rows.append(f"""
                <li id="sp-{k}" data-aos="fade-up">
                    <span class="sr-spec-n" aria-hidden="true">{n:02d}</span>
                    <div>
                        <h3>{name}</h3>
                        <p class="sr-spec-doc">{who}</p>
                    </div>
                    <div>
                        <p>{text}</p>
                        <div class="sr-spec-tx">{links}</div>
                    </div>
                </li>""")
    sec["specialities"] = f"""
    <section class="sr-sec sr-w" id="specialities" aria-labelledby="sr-spec-title">
        <div class="sr-wrap">
            <div class="sr-spec-head" data-aos="fade-up">
                <div>
                    <span class="sr-kicker">Specialities</span>
                    <h2 class="sr-h2" id="sr-spec-title">{c["dept_h2"]}</h2>
                </div>
                <p>Each department below sees patients at the hospital. See
                    <a href="../departments.html">all departments and treatments</a>, or <a href="#appointment">book an appointment</a>.</p>
            </div>
            <ol class="sr-spec">{"".join(rows)}
            </ol>
            <p class="sr-also" data-aos="fade-up"><b>Also at the hospital:</b> Gynaecology &middot; Orthopaedics
                &middot; Paediatrics &middot; Internal Medicine &middot; Neurology &middot; Cardiology</p>
        </div>
    </section>
"""
    sec["facilities"] = f"""
    <section class="sr-sec sr-char" id="facilities" aria-labelledby="sr-fac-title">
        <div class="sr-wrap">
            <div class="sr-fac-top" data-aos="fade-up">
                <div>
                    <span class="sr-kicker">Facilities and patient care</span>
                    <h2 class="sr-h2" id="sr-fac-title">{c["fac_h2"]}</h2>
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
    </section>
"""
    cards = "".join(f"""
                <article class="sr-doc">
                    <span class="sr-doc-ph"><img src="../images/locality/dr-{img}-profile.webp" width="240" height="288"
                            alt="{n}" loading="lazy"></span>
                    <h3>{n}</h3>
                    <p class="sr-doc-role">{role}</p>
                    <p>{quals}</p>
                    <a href="#appointment" data-doctor="{n}" data-dept="{html.escape(dept)}">Book
                        <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
                </article>""" for n, img, role, quals, dept in SR_DOCTORS)
    sec["doctors"] = f"""
    <section id="doctors" aria-labelledby="sr-doc-title">
        <div class="sr-lead-band">
            <figure>
                <img src="../images/dr-deeksha-kapoor-1024.webp" width="1023" height="1537"
                    alt="Dr. Deeksha Kapoor, surgical gastroenterologist, CEO and Medical Head of Advitya Healthcares"
                    loading="lazy">
            </figure>
            <div class="sr-lead-copy" data-aos="fade-up">
                <span class="sr-kicker">{c["doc_h2"]}</span>
                <h2 class="sr-h2" id="sr-doc-title">Dr. Deeksha Kapoor</h2>
                <p class="sr-lead">CEO and Medical Head. Surgical gastroenterology and GI surgical oncology at
                    the hospital are led by Dr. Deeksha Kapoor.</p>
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
            <div class="sr-docs" data-aos="fade-up">{cards}
            </div>
            <p class="sr-docs-more">Consultants in orthopaedics, internal medicine, paediatric surgery, cardiology,
                ENT and more also see patients at the hospital. <a href="../doctors.html">See all doctors</a>.
                OPD days are confirmed when you book.</p>
        </div>
    </section>
"""
    why = "".join(f"""
                <li><h3>{h}</h3>
                    <p>{p}</p></li>""" for h, p in c["reasons"])
    sec["why"] = f"""
    <section class="sr-sec sr-dark" id="why" aria-labelledby="sr-why-title">
        <div class="sr-wrap sr-why">
            <div data-aos="fade-up">
                <span class="sr-kicker">Why consider Advitya</span>
                <h2 class="sr-h2" id="sr-why-title">{c["why_h2"]}</h2>
                <p>{c["why_sub"]}</p>
                <a class="sr-btn sr-btn--light" href="tel:+919211221552"><i class="fa-solid fa-phone"
                        aria-hidden="true"></i> +91 9211221552</a>
            </div>
            <ol class="sr-why-list" data-aos="fade-up" data-aos-delay="80">{why}
            </ol>
        </div>
    </section>
"""
    sec["appointment"] = "\n" + appt
    sec["location"] = f"""
    <section class="sr-sec sr-w" id="location" aria-labelledby="sr-map-title">
        <div class="sr-wrap sr-map">
            <div data-aos="fade-up">
                <span class="sr-kicker">Address and directions</span>
                <h2 class="sr-h2" id="sr-map-title">{c["loc_h2"]}</h2>
                <p class="sr-lead">{c["loc_sub"]}</p>
                <div class="sr-map-acts">
                    <a class="sr-btn sr-btn--blue" href="{SR_DIR}" target="_blank" rel="noopener noreferrer"><i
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
    </section>
"""
    qs = "".join(f"""
                <details class="sr-q"{" open" if n == 0 else ""}>
                    <summary><h3>{q}</h3></summary>
                    <p>{a}</p>
                </details>""" for n, (q, a) in enumerate(c["faqs"]))
    sec["faq"] = f"""
    <section class="sr-sec sr-w" id="faq" aria-labelledby="sr-faq-title">
        <div class="sr-wrap">
            <span class="sr-kicker">Questions</span>
            <h2 class="sr-h2" id="sr-faq-title">{c["faq_h2"]}</h2>
            <div class="sr-faq" data-aos="fade-up">{qs}
            </div>
            <p class="sr-faq-foot">More answers on the <a href="../faqs.html">FAQs page</a>, and practical help
                under <a href="../patient-services.html">patient services</a>.</p>
        </div>
    </section>
"""
    tabs = "".join(f'\n                <li><a href="#sp-{k}">{name}</a></li>' for k, name, *_ in SR_SPECS)
    hero = f"""    <main id="main">

    <section class="sr-hero" aria-labelledby="sr-title">
        <figure class="sr-hero-photo">
            <img src="../images/locality/advitya-hospital-baruipur.webp" width="720" height="1280"
                alt="Front of Advitya Hospital Baruipur on Kulpi Road, Puratan Bazar" fetchpriority="high">
        </figure>
        <div class="sr-hero-doc">
            <a class="alp-btn alp-btn--primary alp-hero-doc" href="../dr-deeksha-kapoor.html">Explore Dr. Deeksha Kapoor&rsquo;s
                profile <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
        </div>
        <div class="sr-wrap">
            <div class="sr-hero-in">
                <div class="sr-hero-copy">
                    <span class="sr-kicker">{c["pill"]}</span>
                    <h1 class="sr-h1" id="sr-title">{c["h1"]} <em>{c["tail"]}</em></h1>
                    <p class="sr-hero-lede">{c["lede"]}</p>
                    <div class="sr-hero-acts">
                        <a class="sr-btn sr-btn--blue" href="#appointment">Book an appointment
                            <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
                        <a class="sr-btn sr-btn--light" href="{SR_DIR}" target="_blank"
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
    </section>

    <nav class="sr-tabs" aria-label="Specialities">
        <div class="sr-wrap">
            <ul>{tabs}
                <li><a href="#doctors">Doctors</a></li>
                <li><a href="#appointment">Book</a></li>
            </ul>
        </div>
    </nav>
"""
    return head + hero + "".join(sec[k] for k in SR_ORDERS[d["order"]]) + "\n" + tail


# pages whose hero is the "doctor" design: big headline, tilted tagline,
# Dr. Deeksha Kapoor's cut-out portrait on a tinted panel (.alp-hD)
HERO_DOCTOR = {"Puratan Bazar"}

# pages whose hero is the "showcase" design: the copy on the left with the
# confirmed facilities as a 2x2 grid of cards; the whole hospital photo,
# large, on the right in a frame on a tilted crimson panel (.alp-hE)
HERO_SHOWCASE = {"Faridpur"}

# side-by-side hero B pages whose photo runs larger (.alp-hB-lg)
HERO_BIG_PHOTO = {"Rabindranagar"}

# "sr" pages whose hero photo is set by hand: sr-hx3 frames it on the left,
# sr-hx2 frames it on the right, both inside the page margins
SR_HERO = {"Madarat": "sr-hx3", "Dey Para": "sr-hx2", "Sardar Para": "sr-hx3", "Pal Para": "sr-hx3", "Muchi Para": "sr-hx3", "Segun Bagan": "sr-hx2", "Basudev Pally": "sr-hx3", "Sahapara Colony": "sr-hx2", "Gaji Para": "sr-hx3", "Khudiram Pally": "sr-hx2", "Hariharpur": "sr-hx3", "Champahati": "sr-hx2", "Atghara": "sr-hx3", "Sasan": "sr-hx3", "Khasmallik": "sr-hx3", "Mirpur": "sr-hx2", "Alampur": "sr-hx3", "Shikharbali": "sr-hx2", "Betberia": "sr-hx2"}

SHOWCASE_CARDS = (
    [("fa-truck-medical", "Trauma care", "Trauma surgery &amp; critical care"),
     ("fa-user-doctor", "At all hours", "Emergency doctor on site 24&times;7")],
    [("fa-scissors", "Operation theatre", "Keyhole and open surgery"),
     ("fa-microscope", "Diagnostics", "Labs, X-ray, ECG and endoscopy")],
)


def showcase_hero(t):
    """the photo, larger, on the right in its tilted frame; the confirmed
    facilities as a 2x2 grid of cards under the copy on the left"""
    m = re.search(r'([ \t]*)<figure class="alp-hero-photo">.*?</figure>\n', t, re.S)
    if not m:
        sys.exit("template changed: hero photo not found (showcase hero)")
    ind = m.group(1)
    fig = "".join("    " + line if line.strip() else line for line in m.group(0).splitlines(True))
    t = t[:m.start()] + f'{ind}<div class="alp-show-ph">\n' + fig + f'{ind}</div>\n' + t[m.end():]

    p = re.search(r'([ \t]*)<ul class="alp-proof">.*?</ul>\n', t, re.S)
    if not p:
        sys.exit("template changed: hero proof row not found (showcase hero)")
    ind = p.group(1)
    items = "".join(f'\n{ind}    <li class="alp-show-card"><i class="fa-solid {ic}" aria-hidden="true"></i>'
                    f'<span><small>{k}</small><b>{v}</b></span></li>'
                    for ic, k, v in SHOWCASE_CARDS[0] + SHOWCASE_CARDS[1])
    cards = f'{ind}<ul class="alp-show-cards" aria-label="Confirmed facilities">{items}\n{ind}</ul>\n'
    return t[:p.end()] + cards + t[p.end():]


def doctor_hero(t):
    t = sub1(r'[ \t]*<p class="alp-lede">.*?</p>\n', "", t, "hero lede (doctor hero)")
    t = sub1(r'[ \t]*<ul class="alp-proof">.*?</ul>\n', "", t, "hero proof (doctor hero)")
    t = sub1(r'<i class="fa-regular fa-calendar-check" aria-hidden="true"></i> Book Appointment</a>',
             'Book an Appointment</a>', t, "hero primary button")
    # second hero button removed at the user's request (2026-12-04)
    t = sub1(r'[ \t]*<a class="alp-btn alp-btn--line" href="#departments">Explore Services.*?</a>\n',
             "", t, "hero second button")
    # the hero keeps the hospital building photo; the doctor's portrait that
    # used to replace it was removed at the user's request (2026-12-04)
    return t


def band_hero(t):
    """centred hero (.alp-hB): the photo sits alone in a wide band, instead of
    a wide crop of a tall photo. (The overlapping facilities card was removed
    at the user's request, 2026-12-04.)"""
    m = re.search(r'([ \t]*)<figure class="alp-hero-photo">.*?</figure>\n', t, re.S)
    if not m:
        sys.exit("template changed: hero photo not found (band hero)")
    ind = m.group(1)
    fig = "".join("    " + line if line.strip() else line for line in m.group(0).splitlines(True))
    return t[:m.start()] + f'{ind}<div class="alp-band">\n' + fig + f'{ind}</div>\n' + t[m.end():]


def build(template, X, R, i, design):
    focus = FOCUSES[i % 7]
    v = (i // 7 + i) % 7                       # (focus, v) is unique across 49 pages
    fx = lambda s: s.replace("{X}", X).replace("{R}", R)
    in_town = X in ("Baruipur", "Puratan Bazar")     # the hospital stands here
    name = page_name(X)
    t = template

    # every page leads as a multispeciality hospital; its care focus follows
    # in the description and the hero text
    h1 = "Multispeciality hospital"
    title = (f"Multispeciality Hospital in {X} | Advitya Hospital Baruipur, Kulpi Road" if in_town
             else f"Multispeciality Hospital for {X} Patients | Advitya Hospital Baruipur")
    desc = (f"Multispeciality hospital for {X} patients: {focus['short']}. "
            "Advitya Hospital Baruipur, call +91 9211221552.")
    social = (f"For patients from {X}: {focus['short']}, at Advitya Hospital Baruipur on Kulpi Road, "
              "Puratan Bazar, Subuddhipur. Book an appointment or get directions.")

    # head + schema
    t = t.replace("Hospital in Subuddhipur, Baruipur | Advitya Hospital Baruipur", html.escape(title))
    t = sub1(r'(<meta name="description" content=")[^"]*', f'<meta name="description" content="{html.escape(desc)}', t, "meta description")
    t = sub1(r'(<meta property="og:description" content=")[^"]*', f'<meta property="og:description" content="{html.escape(social)}', t, "og description")
    t = sub1(r'(<meta name="twitter:description" content=")[^"]*', f'<meta name="twitter:description" content="{html.escape(social)}', t, "twitter description")
    t = sub1(r'"description": "Advitya Hospital is in Subuddhipur[^"]*"', '"description": ' + json.dumps(desc, ensure_ascii=False), t, "schema description")
    t = rep1('"name": "Subuddhipur, Baruipur, South 24 Parganas, West Bengal"',
             '"name": ' + json.dumps(f"{X}, West Bengal", ensure_ascii=False), t, "areaServed")
    t = rep1('"name": "Hospital in Subuddhipur", "item"',
             '"name": ' + json.dumps(f"Multispeciality Hospital for {X}" if not in_town
                                     else f"Multispeciality Hospital in {X}") + ', "item"', t, "breadcrumb name")
    t = t.replace("hospital-in-subuddhipur.html", name)

    items = faq_items(X, focus, v)
    t = sub1(r'"mainEntity": \[.*?\n          \]', faq_schema(items), t, "FAQ schema")

    # hero
    tail = f"in {X}" if in_town else f"for patients from {X}"
    pill, why_h2, loc_h2 = fx(PILL[v]), fx(WHY_H2[v]), fx(LOC_H2[v])
    if in_town:                                 # the hospital is in Baruipur itself
        pill = f"Welcome to Advitya Hospital, {X}"
        why_h2 = f"Why choose Advitya Hospital in {X}"
        loc_h2 = f"Find us on Kulpi Road, {X}"
    t = rep1('<p class="alp-pill">Welcome to Advitya Hospital, Subuddhipur</p>',
             f'<p class="alp-pill">{pill}</p>', t, "hero pill")
    t = sub1(r'<h1 class="alp-h1" id="alp-title">.*?</h1>',
             f'<h1 class="alp-h1" id="alp-title">{h1} <span>{tail}</span></h1>', t, "h1")
    t = sub1(r'<p class="alp-lede">.*?</p>', f'<p class="alp-lede">{fx(focus["lede"])}</p>', t, "hero lede")

    # about
    t = rep1('<span class="alp-eyebrow">Your Local Hospital</span>',
             f'<span class="alp-eyebrow">{fx(EYEBROW[v])}</span>', t, "about eyebrow")
    t = sub1(r'<h2 class="alp-h2" id="alp-about-title">.*?</h2>',
             f'<h2 class="alp-h2" id="alp-about-title">{fx(focus["about_h2"])}</h2>', t, "about h2")
    t = sub1(r'<p class="alp-about-lead">.*?</p>',
             f'<p class="alp-about-lead">{fx(focus["about_lead"])}</p>\n'
             f'                    <p>{fx(focus["about_p"])}</p>', t, "about lead")

    # why
    t = sub1(r'<h2 class="alp-h2" id="alp-why-title">.*?</h2>',
             f'<h2 class="alp-h2" id="alp-why-title">{why_h2}</h2>', t, "why h2")
    t = sub1(r'(?<=</h2>\n)\s*<p class="alp-sub">What families in Subuddhipur.*?</p>',
             f'                <p class="alp-sub">{fx(WHY_SUB[v])}</p>', t, "why sub")
    t = sub1(r'[ \t]*<ol class="alp-reasons">.*?</ol>', reasons_html(focus, v), t, "why list")

    # location
    t = sub1(r'<h2 class="alp-h2" id="alp-loc-title">.*?</h2>',
             f'<h2 class="alp-h2" id="alp-loc-title">{loc_h2}</h2>', t, "location h2")
    t = sub1(r'<p class="alp-sub">The hospital is at Puratan Bazar on Kulpi Road\. Open the\s+map for directions from\s+wherever you are\.</p>',
             f'<p class="alp-sub">{fx(LOC_SUB[v])}</p>', t, "location sub")

    # faq
    t = sub1(r'<p class="alp-sub">Common questions about visiting Advitya Hospital Baruipur from Subuddhipur\. More\s+answers',
             f'<p class="alp-sub">{fx(FAQ_SUB[v])} More\n                    answers', t, "faq sub")
    t = sub1(r'[ \t]*<div class="alp-qs".*?</details>\s*</div>', faq_html(items), t, "faq list")

    # form
    t = rep1('<input type="hidden" name="locality" value="Subuddhipur">',
             f'<input type="hidden" name="locality" value="{html.escape(X)}">', t, "locality field")

    # section headings, on their own rotation
    u = (i * 3 + 2) % 7
    for sid, pool in (("alp-dept-title", DEPT_H2), ("alp-fac-title", FAC_H2), ("alp-doc-title", DOC_H2),
                      ("alp-faq-title", FAQ_H2)):
        t = sub1(rf'<h2 class="alp-h2" id="{sid}">.*?</h2>', f'<h2 class="alp-h2" id="{sid}">{fx(pool[u])}</h2>', t, sid)

    if design.get("engine") == "sr":
        if X in SR_HERO:
            design = dict(design, hero=SR_HERO[X])
        k = v % len(REASONS)
        t = sr_page(t, dict(
            design=design, X=X, pill=pill, h1=h1, tail=tail, lede=fx(focus["lede"]),
            eyebrow=fx(EYEBROW[v]), about_h2=fx(focus["about_h2"]), about_lead=fx(focus["about_lead"]),
            about_p=fx(focus["about_p"]), dept_h2=fx(DEPT_H2[u]), fac_h2=fx(FAC_H2[u]), doc_h2=fx(DOC_H2[u]),
            why_h2=why_h2, why_sub=fx(WHY_SUB[v]),
            reasons=[(focus["why_h3"], focus["why_p"])] + REASONS[k:] + REASONS[:k],
            book_sub=fx(BOOK_SUB[i % len(BOOK_SUB)]), loc_h2=loc_h2, loc_sub=fx(LOC_SUB[v]),
            faq_h2=fx(FAQ_H2[u]), faqs=items))
    else:
        if X in HERO_DOCTOR:
            design = dict(design, hero="alp-hD")
            t = doctor_hero(t)
        elif X in HERO_SHOWCASE:
            design = dict(design, hero="alp-hE")
            t = showcase_hero(t)
        elif design.get("hero") == "alp-hB":
            t = band_hero(t)
            if X in HERO_BIG_PHOTO:
                design = dict(design, big="alp-hB-lg")
        t = apply_design(t, design)

    # the doctors section is the same design on every locality page
    t = ld.apply(t, X)

    tags = dict(emergency="Emergency & trauma", gi="GI & liver surgery", lap="Keyhole surgery", uro="Urology",
                icu="ICU & NICU", cancer="GI cancer surgery", diag="Tests & specialists")
    card = dict(name=X, page=name, tag=tags[focus["key"]], link=f"Hospital for {X}" if not in_town else f"Hospital in {X}",
                text=(f"For patients from {html.escape(X)}: " + focus["short"].replace("24x7", "24&times;7") + "."))
    return name, t, focus["key"], v, card


def main():
    template = open(TEMPLATE, encoding="utf-8").read()

    # the template's own footer list
    own = with_areas(template, "")
    if own is None:
        sys.exit("template changed: footer's Khunti item not found")
    if own != template:
        open(TEMPLATE, "w", encoding="utf-8").write(own)
        template = own

    # the hand-built Subuddhipur and Puratan Bazar pages: only their footer
    # list is refreshed
    for path in (SUBUDDHIPUR, PURATAN):
        live = open(path, encoding="utf-8").read()
        live_own = with_areas(live, "")
        if live_own is None:
            sys.exit(f"{os.path.basename(path)}: footer's Khunti item not found")
        if live_own != live:
            open(path, "w", encoding="utf-8").write(live_own)

    names = [(n, R) for _, R, ns in GROUPS for n in ns]
    assert len({slug(n) for n, _ in names}) == len(names)
    seen, i = set(), 0
    # two layouts: every third page keeps the template's layout (in its own
    # variant), the rest get the "sr" layout in their own skin
    n = len(names) - 1
    alp, sr = designs(n), sr_designs(n)
    looks = [alp[k] if (k % 3 == 0 or names[k + 1][0] in HERO_DOCTOR) else sr[k] for k in range(n)]
    cards = [dict(name="Subuddhipur", page="hospital-in-subuddhipur.html", tag="The hospital is here", home=True,
                  link="Hospital in Subuddhipur",
                  text="On Kulpi Road at Puratan Bazar: 24&times;7 emergency, ICU with ventilator support, "
                       "GI and laparoscopic surgery.")]
    for X, R in names:
        if X == "Subuddhipur":
            continue
        if X in CUSTOM:                 # i still advances: the other pages keep their design
            cards.append(dict(name=X, **CUSTOM[X]))
            seen.add(CUSTOM[X]["page"])     # built by its own script: never removed here
            i += 1
            continue
        name, text, key, v, card = build(template, X, R, i, looks[i])
        cards.append(card)
        seen.add(name)
        open(os.path.join(ROOT, "locations", name), "w", encoding="utf-8").write(text)
        i += 1
    print(f"built {i - len(CUSTOM)} locality pages, {len(CUSTOM)} hand-built")

    # pages for localities no longer in the list
    for f in sorted(os.listdir(os.path.join(ROOT, "locations"))):
        if f.startswith("hospital-in-") and f.endswith(".html") and f not in seen \
                and f != "hospital-in-subuddhipur.html":
            os.remove(os.path.join(ROOT, "locations", f))
            print("  removed", f)

    page = with_areas(hub(template, cards), "", current=True)
    open(os.path.join(ROOT, "locations", "index.html"), "w", encoding="utf-8").write(page)
    print("built locations/index.html")

    # the shared footer on the root pages
    done = 0
    for f in sorted(os.listdir(ROOT)):
        if not f.endswith(".html"):
            continue
        p = os.path.join(ROOT, f)
        text = open(p, encoding="utf-8").read()
        if "hv-foot-contact" not in text:
            continue
        new = with_areas(text, "locations/")
        if new is None:
            print("  skipped (no Khunti item in footer):", f)
            continue
        if new != text:
            open(p, "w", encoding="utf-8").write(new)
        done += 1
    print(f"footer list on {done} root pages")


if __name__ == "__main__":
    main()
