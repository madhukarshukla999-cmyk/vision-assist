"""Startup and Entrepreneurship report for Vision-Assist (business focus)."""

import startup_figures  # noqa: F401  (registers business figures)

TITLE = "Vision-Assist: An AI-Based Wearable System for Indian Currency Recognition for the Visually Impaired"
OUTPUT_NAME = "Startup_Report_Vision-Assist.pdf"
DOC_OPTIONS = {
    "header": ("MPDRECG - CSE", "", "Startup & Entrepreneurship"),
    "footer_title": "Vision-Assist: Business Plan",
    "report_type": "Startup and Entrepreneurship Report",
    "guide_label": "SUBMITTED TO:",
}


def build(d):
    d.cover(
        TITLE,
        "Dr. C.L.P. Gupta",
        [
            "Saurabh Shukla (2312140100057)",
            "Madhukar Shukla (2312140100030)",
            "Abhijeet Singh (2312140100001)",
            "Dhananjay Chaudhary (2312140100025)",
        ],
        "December 2026",
        [
            "Department of Computer Science & Engineering",
            "Maa Pateshwari Devi, Rajkiya Engineering College, Gonda",
            "Dr. A.P.J. Abdul Kalam Technical University",
        ],
    )
    d.toc()
    for ch in (executive_summary, problem, solution, market, customers, competition, business_model,
               pricing, go_to_market, operations, team, financials, funding, legal, risks, impact,
               roadmap, conclusion, references):
        ch(d)


def executive_summary(d):
    d.h1("1 Executive Summary")
    d.p(
        "**Vision-Assist** is a student startup idea from the Department of Computer Science & Engineering, "
        "MPDREC Gonda. It is a pair of ordinary-looking glasses with a small camera, a button and a speaker. "
        "When a blind user presses the button, the glasses photograph the banknote in their hand, an AI model "
        "recognises the denomination, and the glasses quietly say \u201cThis is a hundred rupee note\u201d."
    )
    d.table(
        ["Item", "Summary"],
        [
            ["Problem", "Blind and low-vision people in India handle cash every day but cannot reliably tell notes apart. "
                        "This leads to slow payments, dependence on others and short-changing."],
            ["Solution", "Hands-free, discreet AI glasses that recognise all six circulating notes (\u20b910 to \u20b9500) and speak the result."],
            ["Customers", "About 50 lakh blind people in India; buyers are users and families, NGOs and blind schools, "
                          "CSR programmes and government assistive-device schemes."],
            ["Why now", "Cash is still widely used (\u20b940 lakh crore in circulation in January 2026), and low-cost AI chips "
                        "and cameras now make a sub-\u20b96,000 device possible."],
            ["Business model", "Device sales at \u20b95,999 through four channels (direct, NGO/CSR, government schemes, banks), "
                               "with an optional yearly care plan."],
            ["Unit economics", "Estimated cost \u20b92,750 per unit at volume; net realisation \u20b95,000; gross margin about 45%."],
            ["Traction so far", "Working AI pipeline (84.77% baseline accuracy), 2.74 MB phone-ready model, complete hardware design."],
            ["Funding need", "About \u20b950 lakh over two years, from university, state and central startup schemes plus CSR grants."],
            ["Goal", "10,000 devices a year by Year 3, when the company reaches operating break-even."],
        ],
        widths=[1, 3.6],
        caption="Vision-Assist at a glance",
    )
    d.p(
        "This report looks at Vision-Assist as a business: the customer and the problem, market size, "
        "competition, the business model, pricing and costs, how the product reaches users, the team, a "
        "three-year financial plan, funding sources, legal requirements, risks and social impact. The technical "
        "work is summarised only where it supports a business point."
    )


def problem(d):
    d.h1("2 The Problem and the Opportunity")
    d.h2("2.1 A Daily Problem for Millions")
    d.p(
        "India\u2019s National Blindness and Visual Impairment Survey (2015\u201319) estimated the prevalence of blindness "
        "at 0.36% and of visual impairment at 2.55% [1]. Applied to a population of about 140 crore, this means "
        "roughly **50 lakh blind people** and about **3.5 crore people with some visual impairment**. These are our "
        "estimates from the survey percentages."
    )
    d.p("For these people, paying for groceries, a rickshaw ride or checking change is a moment of uncertainty:")
    d.bullets(
        [
            "**Notes are hard to tell apart by touch.** The raised marks on notes wear off quickly, and old-series and "
            "new-series notes of the same value look and feel different.",
            "**Dependence on others.** The user must trust the shopkeeper or a stranger to tell them which note they hold.",
            "**Short-changing.** A user cannot check on the spot whether the change they received is correct.",
            "**Loss of dignity.** Asking for help in public for something as routine as paying draws attention.",
        ]
    )
    d.h2("2.2 Cash Is Not Going Away")
    d.p(
        "Digital payments have grown fast, but cash use in India has grown too. Currency in circulation reached a "
        "record of about \u20b940 lakh crore in January 2026 [2], and an RBI survey in 2026 found a strong preference for "
        "cash among households and small retailers [3]. Many visually impaired people are elderly, rural or "
        "daily-wage earners, the groups that rely on cash the most."
    )
    d.p(
        "RBI data also shows that the six denominations Vision-Assist recognises (\u20b910, \u20b920, \u20b950, \u20b9100, \u20b9200 "
        "and \u20b9500) make up about **94% of all banknotes in circulation by number** [4]. A device that reads these "
        "six notes covers almost every note a user will meet."
    )
    d.table(
        ["Denomination", "Notes in circulation (lakh pieces)", "Share of all notes"],
        [
            ["\u20b9500", "7,58,838", "41.8%"],
            ["\u20b910", "2,96,360", "16.3%"],
            ["\u20b9100", "2,84,015", "15.6%"],
            ["\u20b920", "1,49,417", "8.2%"],
            ["\u20b950", "1,12,398", "6.2%"],
            ["\u20b9200", "1,06,042", "5.8%"],
            ["**Six notes covered**", "**17,07,070**", "**93.9%**"],
        ],
        widths=[1.2, 2, 1.2],
        caption="Banknotes in circulation by denomination (RBI data [4]; shares calculated by the team)",
    )
    d.h2("2.3 Why Existing Options Fall Short")
    d.p(
        "The Reserve Bank of India\u2019s free **MANI** app, launched on 1 January 2020, identifies notes when the user "
        "points a phone camera at them and announces the result in Hindi or English [5]. It proves that the need is "
        "real and recognised at the national level. But the user has to take out the phone, open the app and aim "
        "it with one hand while holding the note with the other. This is awkward without sight and noticeable in "
        "a shop. Imported smart glasses are hands-free but cost lakhs of rupees."
    )
    d.p(
        "The opportunity is the gap between these two: a **hands-free, discreet device priced for Indian buyers**, "
        "focused on the one task users perform most often."
    )


def solution(d):
    d.h1("3 Our Solution and Value Proposition")
    d.h2("3.1 The Product")
    d.p(
        "Vision-Assist looks like a pair of thick-framed spectacles. A small camera, a button, a speaker and a "
        "rechargeable battery are hidden in the frame. Using it takes three seconds:"
    )
    d.numbered(
        [
            "Hold the note in front of you and press the button on the side of the glasses.",
            "A small light switches on and the camera takes a photo.",
            "The AI model recognises the note, and the speaker says the value privately, for example \u201cThis is a five hundred rupee note\u201d.",
            "If the photo is unclear, the glasses say \u201cPlease hold the note properly and try again\u201d instead of guessing.",
        ]
    )
    d.figure("context", "How a user interacts with Vision-Assist", 2.0)
    d.h2("3.2 Value Proposition")
    d.table(
        ["Customer need", "How Vision-Assist meets it"],
        [
            ["Know the note quickly", "One button press; answer in about three seconds"],
            ["Not depend on others", "Works alone, every time, without asking anyone"],
            ["Not stand out in public", "Looks like normal glasses; audio is quiet and private"],
            ["Trust the answer", "Speaks only when confident; otherwise asks to try again"],
            ["Affordable", "\u20b95,999, within the government ADIP aid limit of \u20b915,000"],
            ["Works anywhere", "Recognition runs offline; no internet or data pack needed"],
            ["Indian notes, old and new", "Trained on Indian banknotes of both series"],
        ],
        widths=[1.4, 3],
        caption="Value proposition",
    )
    d.h2("3.3 What Has Been Built So Far")
    d.p(
        "As part of the final-year project, the team has already built the core technology. This lowers the "
        "risk for any investor or incubator."
    )
    d.table(
        ["Component", "Status"],
        [
            ["AI model", "Trained on 13,467 images; 84.77% accuracy in the first version; target 95%"],
            ["Phone-ready model", "Compressed to 2.74 MB, small enough for a mid-range phone or edge device"],
            ["Safety rule", "Confidence threshold of 0.90 chosen so that wrong spoken answers stay rare"],
            ["Hardware design", "All components selected, wiring fixed, power and safety rules written"],
            ["Audio prompts", "Spoken messages stored on the glasses for every result"],
            ["Code", "Version-controlled on GitHub with automated tests"],
        ],
        widths=[1.2, 3.4],
        caption="Technology readiness",
    )
    d.photos(
        [
            ("image1.jpeg", "ESP32-S3 controller"),
            ("image2.jpeg", "OV2640 camera"),
            ("image3.jpeg", "Audio amplifier"),
            ("image7.jpeg", "Rechargeable battery"),
            ("image8.jpeg", "USB-C charger"),
            ("image4.jpeg", "Push button"),
        ],
        "Low-cost, locally available components used in the device",
    )
    d.h2("3.4 Unique Selling Points")
    d.bullets(
        [
            "**Hands-free:** a low-cost wearable built specifically for recognising Indian currency.",
            "**Discreet:** no phone in hand, no visible gadget.",
            "**Honest AI:** asks the user to retry rather than risk a wrong answer.",
            "**Low cost:** built from components that cost about \u20b93,000 at single-unit prices.",
            "**Made in India:** components and frame can be sourced and assembled locally.",
        ]
    )


def market(d):
    d.h1("4 Market Analysis")
    d.h2("4.1 Market Size")
    d.p(
        "Market size is estimated top-down using three levels. **TAM** (total addressable market) is everyone who "
        "could benefit. **SAM** (serviceable available market) is the part our product is designed for. **SOM** "
        "(serviceable obtainable market) is what we can realistically sell in three years."
    )
    d.figure("market", "Market size estimate (TAM, SAM, target and SOM)", 3.2)
    d.table(
        ["Level", "Definition", "People / units", "Value at \u20b95,000 per device", "Basis"],
        [
            ["TAM", "All people with visual impairment", "\u2248 3.5 crore", "\u2248 \u20b917,500 crore", "2.55% of ~140 crore [1]"],
            ["SAM", "Blind people", "\u2248 50 lakh", "\u2248 \u20b92,500 crore", "0.36% of ~140 crore [1]"],
            ["Target", "Blind people with a smartphone who handle cash", "\u2248 20 lakh", "\u2248 \u20b91,000 crore", "Team assumption: 40% of SAM"],
            ["SOM", "Units sold in 3 years", "13,500", "\u2248 \u20b96.75 crore", "Sales plan (Chapter 12)"],
        ],
        widths=[0.6, 1.6, 0.9, 1.1, 1.4],
        caption="Market size calculation",
    )
    d.p(
        "Even the three-year sales plan is less than 1% of the target segment. The plan therefore does not depend "
        "on winning a large share of the market, only on reaching users through the right channels."
    )
    d.h2("4.2 Industry Trends")
    d.bullets(
        [
            "Market research estimates the Indian assistive technology market at about USD 2.6 billion in 2026 [6].",
            "The global market for visually impaired assistive technology is projected to grow from about USD 2.4 billion "
            "in 2025 to about USD 5.1 billion by 2035, around 7.9% a year [7].",
            "Government focus on disability inclusion: the Rights of Persons with Disabilities Act, 2016, the Accessible "
            "India Campaign and the ADIP scheme for assistive devices [8].",
            "Falling hardware costs: AI-capable microcontrollers and cameras now cost a few hundred rupees.",
            "Indian assistive-tech companies have shown the model works at scale; for example, Torchit reports over "
            "50,000 devices distributed with governments, non-profits and schools [9].",
        ]
    )
    d.h2("4.3 PESTEL Analysis")
    d.table(
        ["Factor", "Effect on Vision-Assist"],
        [
            ["Political", "Strong government support for disability inclusion and startups (Startup India, UP Startup Policy)"],
            ["Economic", "Price-sensitive buyers; government aid (ADIP) and CSR funds reduce the cost for the user"],
            ["Social", "Growing awareness of disability rights; stigma makes a discreet design important"],
            ["Technological", "Cheap edge-AI chips; risk that phone apps improve and reduce demand"],
            ["Environmental", "Rechargeable battery reduces waste; e-waste handling needed at end of life"],
            ["Legal", "Battery safety, consumer protection, data-privacy and electronics certification rules apply"],
        ],
        widths=[1, 3.6],
        caption="PESTEL analysis",
    )


def customers(d):
    d.h1("5 Customer Segments and Personas")
    d.h2("5.1 Who Uses and Who Pays")
    d.p(
        "In assistive technology the user and the buyer are often different. Vision-Assist targets four buyer "
        "segments that all serve the same user."
    )
    d.table(
        ["Segment", "Who pays", "Why they buy", "Buying process"],
        [
            ["Individual users", "User or family", "Independence when handling money", "Online, opticians, word of mouth"],
            ["NGOs and blind schools", "NGO budget, donors", "Distribute to students and members", "Bulk orders after a pilot"],
            ["CSR programmes", "Companies (CSR funds)", "Measurable social impact", "Annual CSR project proposals"],
            ["Government schemes", "ADIP scheme, state departments", "Provide aids to eligible beneficiaries", "Empanelment and tenders"],
            ["Banks", "Bank (accessibility budget)", "Serve visually impaired customers", "Pilot with a branch network"],
        ],
        widths=[1.1, 1.1, 1.4, 1.4],
        caption="Customer segments",
    )
    d.h2("5.2 User Personas")
    d.p("The personas below are illustrative, built from the problem described in Chapter 2.")
    d.table(
        ["", "Ramesh, 52", "Pooja, 19", "Kamla Devi, 68"],
        [
            ["Situation", "Blind since 30; runs a small tea stall in Gonda", "Blind college student in Lucknow", "Low vision from age; lives with family in a village"],
            ["Daily cash use", "Dozens of small payments and change every day", "Bus fares, canteen, shopping", "Pension cash, vegetable vendor"],
            ["Pain", "Customers sometimes give the wrong note", "Feels self-conscious using a phone app in public", "Cannot use a smartphone app on her own"],
            ["What she / he values", "Speed and accuracy", "Looks normal, private audio", "One button, nothing else to learn"],
            ["Likely buyer", "Self, through ADIP aid", "Family or college NGO", "Family or CSR distribution"],
        ],
        widths=[0.9, 1.3, 1.3, 1.3],
        caption="Illustrative user personas",
    )
    d.h2("5.3 Customer Validation Plan")
    d.p(
        "The personas still need to be tested with real users. Before production, the team will interview at least "
        "30 visually impaired people through local NGOs and blind schools, and run a hands-on trial with 20 users. "
        "The trial will measure how often the device gives the right answer, how long it takes and whether users "
        "would buy it at \u20b95,999."
    )


def competition(d):
    d.h1("6 Competitive Analysis")
    d.h2("6.1 Competitors and Substitutes")
    d.table(
        ["Option", "Price to user", "Hands-free", "Indian notes", "Main weakness"],
        [
            ["Touch / help from others", "Free", "Yes", "Partly", "Unreliable; depends on others"],
            ["RBI MANI app [5]", "Free", "No", "Yes", "Phone must be held and aimed"],
            ["General AI apps on phones", "Free to low", "No", "Varies", "Not focused on currency; phone in hand"],
            ["Torchit Jyoti AI glasses [9]", "Under USD 200", "Yes", "General", "Multi-purpose; higher price"],
            ["Imported smart glasses (OrCam, Envision)", "USD 3,000+ [10]", "Yes", "Limited", "Far too costly for most Indian users"],
            ["**Vision-Assist**", "**\u20b95,999**", "**Yes**", "**Yes, old and new**", "New brand; single purpose"],
        ],
        widths=[1.5, 0.9, 0.7, 0.9, 1.6],
        caption="Comparison with competitors and substitutes",
    )
    d.p(
        "The strongest substitute is the **free MANI app**. Vision-Assist does not compete on price with it. It "
        "competes on convenience and dignity: a user who handles cash many times a day saves effort with every "
        "transaction and does not have to bring out a phone. Users who are happy with MANI are not our first target."
    )
    d.figure("positioning", "Positioning map: price against hands-free convenience", 3.6)
    d.h2("6.2 SWOT Analysis")
    d.table(
        ["Strengths", "Weaknesses"],
        [
            ["\u2022 Hands-free and discreet\n\u2022 Low cost (about \u20b93,000 in parts)\n\u2022 Offline and private\n\u2022 Core AI and hardware design already done",
             "\u2022 Single function (currency only)\n\u2022 Accuracy still being improved (84.77% to 95% target)\n\u2022 No brand or sales history\n\u2022 Student team with limited business experience"],
            ["**Opportunities**", "**Threats**"],
            ["\u2022 Government aid schemes (ADIP) and CSR funding\n\u2022 Add more features later: coins, text reading\n\u2022 Export to other cash-heavy countries\n\u2022 Partnerships with banks",
             "\u2022 Free phone apps keep improving\n\u2022 Bigger assistive-tech firms add currency reading\n\u2022 Slow government procurement\n\u2022 New note designs need model updates"],
        ],
        widths=[1, 1],
        caption="SWOT analysis",
    )
    d.h2("6.3 Competitive Advantage")
    d.p(
        "Our advantage comes from focus and cost. Because the device does one job, the hardware is simple and cheap, "
        "the user experience is one button, and the AI model can be trained deeply on Indian notes. Over time the "
        "advantage grows through a larger dataset of real Indian notes in real conditions, relationships with NGOs "
        "and government channels, and a registered design."
    )


def business_model(d):
    d.h1("7 Business Model")
    d.h2("7.1 Lean Canvas")
    d.table(
        ["Block", "Vision-Assist"],
        [
            ["Problem", "Blind people cannot identify notes reliably; phone apps need hands and attention; imported glasses are too costly"],
            ["Customer segments", "Blind cash users (early adopters: working adults and students); NGOs; CSR; government schemes; banks"],
            ["Unique value proposition", "Know any Indian note in three seconds, hands-free, without anyone noticing"],
            ["Solution", "AI glasses with a button, camera and private speaker; offline recognition"],
            ["Channels", "NGOs and blind schools, ADIP / state schemes, CSR partners, online store, opticians"],
            ["Revenue streams", "Device sale (\u20b95,999); optional care plan (\u20b9499 / year); bulk institutional orders"],
            ["Cost structure", "Components, frame and assembly; R&D; certification; field trials and support staff"],
            ["Key metrics", "Units sold, recognition accuracy in the field, daily active use, repeat institutional orders"],
            ["Unfair advantage", "Large dataset of Indian notes in real conditions; low-cost design; early NGO and scheme relationships"],
        ],
        widths=[1.2, 3.4],
        caption="Lean canvas",
    )
    d.h2("7.2 Revenue Channels")
    d.figure("business_model", "Business model: one product, four buyer channels", 3.4)
    d.p(
        "Most early volume is expected from institutional buyers (NGOs, CSR and government schemes), because they "
        "buy in bulk and already serve our users. Direct sales build the brand and give feedback from users."
    )
    d.h2("7.3 Revenue Streams")
    d.bullets(
        [
            "**Device sales:** the main source of revenue.",
            "**Care plan:** \u20b9499 per year for battery replacement, repairs and model updates when new notes are issued. "
            "This revenue is not included in the financial plan, to keep the plan conservative.",
            "**Institutional contracts:** bulk supply with training and support for NGOs, schools and government buyers.",
            "**Future products:** coin and text reading on the same hardware (see Chapter 17).",
        ]
    )


def pricing(d):
    d.h1("8 Pricing and Unit Economics")
    d.h2("8.1 Cost of One Device")
    d.p(
        "The table shows the estimated cost of components for one prototype at retail prices, and the expected "
        "cost when buying 1,000 units or more. The prices are team estimates from online electronics stores and "
        "must be confirmed with supplier quotes."
    )
    d.table(
        ["Component", "Prototype (\u20b9)", "At volume (\u20b9)"],
        [
            ["ESP32-S3 board with OV2640 camera", "1,200", "850"],
            ["MAX98357A amplifier + speaker", "330", "220"],
            ["Li-ion battery, TP4056 charger, boost converter", "300", "220"],
            ["Button, LED, MOSFET, resistors, wiring", "120", "60"],
            ["Small PCB / connectors", "150", "100"],
            ["3D-printed frame", "400", "250"],
            ["Assembly and quality test", "300", "250"],
            ["Packaging, Braille label, audio guide", "150", "150"],
            ["Warranty reserve", "100", "100"],
            ["User training and after-sales support", "\u2013", "550"],
            ["**Total cost per device**", "**3,050**", "**2,750**"],
        ],
        widths=[2.6, 1, 1],
        caption="Estimated cost per device",
    )
    d.p(
        "User training and after-sales support covers teaching each new user to use the device (usually through a "
        "partner NGO), the phone helpline and software updates. For prototypes the team does this work itself."
    )
    d.h2("8.2 Price")
    d.p("The proposed price is **\u20b95,999 (MRP)**. It was chosen for three reasons:")
    d.bullets(
        [
            "**It fits government aid.** The ADIP scheme gives eligible users (monthly income up to \u20b930,000) aids worth up "
            "to \u20b915,000 once every three years [8]. At \u20b95,999 the device fits easily within this limit.",
            "**It is far below imported glasses**, which cost lakhs of rupees, and below general AI glasses.",
            "**It leaves a healthy margin** to pay for support, field trials and channel partners.",
        ]
    )
    d.h2("8.3 Unit Economics")
    d.table(
        ["Item", "Per device (\u20b9)"],
        [
            ["MRP (including GST)", "5,999"],
            ["Net realisation after GST and channel discounts (estimate)", "5,000"],
            ["Cost per device at volume", "2,750"],
            ["**Gross margin**", "**2,250 (45%)**"],
        ],
        widths=[3, 1.4],
        caption="Unit economics",
    )
    d.p(
        "GST will be charged at the rate that applies to the product. Some assistive devices for persons with "
        "disabilities attract a concessional rate, which would allow a lower price; this will be confirmed with a "
        "tax adviser."
    )


def go_to_market(d):
    d.h1("9 Go-to-Market Strategy")
    d.h2("9.1 Phased Launch")
    d.table(
        ["Phase", "Focus", "Activities", "Success measure"],
        [
            ["1. Pilot", "Prove the product", "100 devices with 2 NGOs or blind schools in eastern UP; weekly feedback", "80% of users still using it after 1 month"],
            ["2. Institutional", "Bulk buyers", "Apply for ADIP empanelment; CSR proposals; state disability departments", "First bulk order of 500+ units"],
            ["3. Direct", "Individual buyers", "Online store, accessible website, opticians, disability fairs", "1,000 direct sales a year"],
            ["4. Scale", "National reach", "Distributor network, banks, export to cash-heavy countries", "10,000 units a year"],
        ],
        widths=[0.9, 1, 2.2, 1.4],
        caption="Go-to-market phases",
    )
    d.h2("9.2 Marketing Approach")
    d.p(
        "Our users cannot see ads, so marketing must work through **sound, touch and trusted people**:"
    )
    d.bullets(
        [
            "**Demonstrations:** let users try the device at blind schools, NGO meetings and disability fairs.",
            "**Word of mouth:** visually impaired communities are close-knit; a referral reward for each new user.",
            "**Audio content:** short audio stories on WhatsApp groups and community radio.",
            "**Accessible website:** fully screen-reader compatible, with a phone number for orders.",
            "**Partners as ambassadors:** NGOs and special educators recommend the device to members and students.",
            "**Media and awards:** student innovation and startup competitions give free visibility.",
        ]
    )
    d.h2("9.3 Customer Support")
    d.p(
        "Support will be voice-first: a phone helpline in Hindi and English, a spoken self-test on the device, "
        "and doorstep replacement through NGO partners in the pilot region."
    )


def operations(d):
    d.h1("10 Operations Plan")
    d.h2("10.1 Value Chain")
    d.figure("value_chain", "Value chain from components to after-sales", 1.6)
    d.h2("10.2 Production")
    d.bullets(
        [
            "**Year 1:** assembly in the college or incubator lab using 3D printers and hand assembly, up to about 50 units a month.",
            "**Year 2:** a small rented workshop with trained assemblers; a custom PCB to cut assembly time.",
            "**Year 3:** contract manufacturing with an electronics manufacturing services (EMS) partner; injection-moulded frames.",
        ]
    )
    d.h2("10.3 Suppliers")
    d.p(
        "All components are standard parts sold by many Indian distributors, so there is no single-supplier risk. "
        "The team will keep at least two approved suppliers for each critical part (controller board, camera, battery)."
    )
    d.h2("10.4 Quality")
    d.p(
        "Every unit will pass a test before packing: button, light, camera, speaker, battery charge and a "
        "recognition test on a set of reference notes. Batteries will be bought only as protected cells from "
        "reputable suppliers, following the safety rules in the hardware design."
    )


def team(d):
    d.h1("11 Team and Organisation")
    d.h2("11.1 Founding Team")
    d.p("The proposed startup roles build on each member\u2019s role in the project.")
    d.table(
        ["Name", "Project role", "Proposed startup role", "Responsibilities"],
        [
            ["Saurabh Shukla", "Developer", "Technology lead", "AI model, product architecture, technical partnerships"],
            ["Madhukar Shukla", "Developer", "Product and software lead", "App, firmware, data pipeline, product roadmap"],
            ["Abhijeet Singh", "Designer", "Design and brand lead", "Frame design, user experience, packaging, marketing"],
            ["Dhananjay Chaudhary", "Tester", "Quality and operations lead", "Testing, user trials, suppliers, production quality"],
        ],
        widths=[1.2, 0.9, 1.3, 2],
        caption="Founding team",
    )
    d.h2("11.2 Mentors and Advisers")
    d.bullets(
        [
            "**Dr. Arpit Jain**, project guide: technical mentoring.",
            "**Dr. C.L.P. Gupta**: startup and entrepreneurship guidance.",
            "**Advisers to be added:** a representative of a blind persons\u2019 organisation, a chartered accountant and an "
            "assistive-technology distributor.",
        ]
    )
    d.h2("11.3 Hiring Plan")
    d.table(
        ["Year", "New roles"],
        [
            ["Year 1", "Founders only; interns from the college for testing and data collection"],
            ["Year 2", "2 assemblers, 1 field coordinator, 1 support executive"],
            ["Year 3", "Sales manager for institutional buyers, embedded engineer, 4 more production staff"],
        ],
        widths=[0.8, 3.6],
        caption="Hiring plan",
    )


def financials(d):
    d.h1("12 Financial Plan")
    d.p(
        "The projections below are **planning estimates**, not forecasts. They are based on the unit economics in "
        "Chapter 8 and the sales plan in Chapter 9, and will be updated after the pilot."
    )
    d.h2("12.1 Key Assumptions")
    d.table(
        ["Assumption", "Value"],
        [
            ["Units sold", "Year 1: 500; Year 2: 3,000; Year 3: 10,000"],
            ["Net realisation per unit", "\u20b95,000"],
            ["Cost per unit", "\u20b92,750"],
            ["Care-plan revenue", "Not included (conservative)"],
            ["Operating costs", "Year 1: \u20b930 lakh; Year 2: \u20b990 lakh; Year 3: \u20b92 crore"],
        ],
        widths=[1.6, 3],
        caption="Financial assumptions",
    )
    d.h2("12.2 Three-Year Projection")
    d.table(
        ["\u20b9 lakh", "Year 1", "Year 2", "Year 3"],
        [
            ["Revenue", "25.00", "150.00", "500.00"],
            ["Cost of goods sold", "13.75", "82.50", "275.00"],
            ["**Gross profit**", "**11.25**", "**67.50**", "**225.00**"],
            ["Operating costs", "30.00", "90.00", "200.00"],
            ["**Operating profit (EBITDA)**", "**\u221218.75**", "**\u221222.50**", "**25.00**"],
            ["Cumulative", "\u221218.75", "\u221241.25", "\u221216.25"],
        ],
        widths=[1.8, 1, 1, 1],
        caption="Projected profit and loss",
    )
    d.figure("revenue", "Projected revenue and total cost", 3.2)
    d.h2("12.3 Year-1 Operating Costs")
    d.table(
        ["Head", "\u20b9 lakh"],
        [
            ["Founder stipends (4 \u00d7 \u20b915,000 \u00d7 12 months)", "7.20"],
            ["Product development and certification", "6.00"],
            ["Pilot, field trials and marketing", "5.00"],
            ["Tools and equipment (3D printer, test equipment)", "4.00"],
            ["Legal, company registration, IP", "2.00"],
            ["Incubator space and utilities", "2.00"],
            ["Travel and field operations", "2.00"],
            ["Contingency", "1.80"],
            ["**Total**", "**30.00**"],
        ],
        widths=[3, 1],
        caption="Year-1 operating costs",
    )
    d.h2("12.4 Break-even")
    d.p(
        "Each device contributes \u20b92,250 towards fixed costs. With Year-3 operating costs of \u20b92 crore, the "
        "company breaks even at about **8,900 devices a year**:"
    )
    d.eq("Break-even units = Operating costs / Margin per unit = \u20b92,00,00,000 / \u20b92,250 \u2248 8,900")
    d.p(
        "The plan reaches operating profit in Year 3 at 10,000 units. The cumulative loss before break-even is about "
        "\u20b941 lakh, which sets the funding need at about \u20b950 lakh including a buffer."
    )


def funding(d):
    d.h1("13 Funding Strategy")
    d.h2("13.1 Funding Need and Use of Funds")
    d.table(
        ["Use", "\u20b9 lakh", "Share"],
        [
            ["Product completion and certification", "10", "20%"],
            ["Inventory and working capital", "15", "30%"],
            ["Pilot, trials and marketing", "10", "20%"],
            ["Team stipends and early hires", "10", "20%"],
            ["Legal, IP and contingency", "5", "10%"],
            ["**Total**", "**50**", "**100%**"],
        ],
        widths=[2.4, 0.8, 0.8],
        caption="Use of funds",
    )
    d.h2("13.2 Sources of Funding")
    d.p("The plan uses non-dilutive grants first, so the founders keep ownership in the early stage.")
    d.table(
        ["Stage", "Source", "Typical support", "Notes"],
        [
            ["Prototype", "AKTU Innovation Hub", "\u20b91 lakh for student innovation projects [11]", "Available to AKTU students"],
            ["Prototype", "College / department funds, hackathon prizes", "Small grants and prizes", "Smart India Hackathon and similar"],
            ["Prototype", "DST NIDHI-PRAYAS (through a host incubator)", "Up to \u20b910 lakh for prototype development", "Apply through an approved PRAYAS centre"],
            ["Early startup", "UP Startup Policy", "Sustenance allowance, incubation and other incentives [12]", "Requires recognition and an incubator in UP"],
            ["Early startup", "Startup India Seed Fund Scheme", "Up to \u20b920 lakh grant and \u20b950 lakh debt [13]", "Through empanelled incubators; check current call"],
            ["Growth", "CSR grants", "Project-based funding", "Companies\u2019 CSR budgets for disability inclusion"],
            ["Growth", "Impact investors / angel networks", "Equity investment", "After pilot results and first orders"],
        ],
        widths=[0.9, 1.5, 1.6, 1.5],
        caption="Funding sources",
    )
    d.p(
        "Scheme amounts and deadlines change, so each scheme\u2019s current guidelines will be checked before applying. "
        "For example, one source reports that new applications to the Seed Fund Scheme closed on 31 May 2026 [13]."
    )


def legal(d):
    d.h1("14 Legal, Intellectual Property and Compliance")
    d.h2("14.1 Company Formation")
    d.p(
        "The team plans to register a **Private Limited Company**. This structure suits external investment and "
        "allows **DPIIT recognition** under Startup India, which opens access to the Seed Fund Scheme, tax "
        "benefits and easier compliance for eligible startups."
    )
    d.h2("14.2 Intellectual Property")
    d.table(
        ["IP type", "What is protected", "Action"],
        [
            ["Design registration", "The look of the glasses frame", "File after the final frame design"],
            ["Trademark", "The name and logo \u201cVision-Assist\u201d", "Search and file early, as names are easy to lose"],
            ["Patent (to assess)", "Any new method in the hardware or recognition system", "Prior-art search with the AKTU Kalam Patent Centre"],
            ["Copyright and trade secret", "Software, trained model, dataset", "Keep source code and dataset access controlled"],
        ],
        widths=[1.2, 1.8, 1.8],
        caption="Intellectual property plan",
    )
    d.p(
        "The project uses open-source software and public datasets during development. Their licences will be "
        "checked, and the commercial model will be trained on the team\u2019s own photographs so that the company owns "
        "its training data."
    )
    d.h2("14.3 Compliance")
    d.bullets(
        [
            "**Battery and electronics safety:** applicable BIS certification for the battery and charger.",
            "**Wireless equipment:** Wi-Fi modules must meet the applicable equipment-approval rules.",
            "**Data privacy:** images are processed without storing personal data, in line with the Digital Personal Data Protection Act, 2023.",
            "**Consumer protection:** clear warranty, return policy and accessible product information.",
            "**E-waste:** take-back of old devices and batteries through authorised recyclers.",
            "**Accessibility:** product manuals in audio and Braille, and an accessible website.",
        ]
    )
    d.h2("14.4 Responsible Claims")
    d.p(
        "Like the RBI\u2019s own MANI app [5], Vision-Assist identifies the denomination of a note; it does **not** check "
        "whether a note is genuine. This will be stated clearly in all marketing and in the spoken instructions."
    )


def risks(d):
    d.h1("15 Risks and Mitigation")
    d.table(
        ["Risk", "Likelihood", "Impact", "Mitigation"],
        [
            ["Accuracy is not good enough in real use", "Medium", "High", "Train on own photos in real conditions; retry-instead-of-guess rule; field trials before sale"],
            ["Users prefer the free MANI app", "Medium", "High", "Target users who handle cash often; prove time saved in trials"],
            ["Slow government procurement", "High", "Medium", "Balance with NGO, CSR and direct sales"],
            ["Larger company launches similar glasses", "Medium", "Medium", "Move fast, focus on price and Indian notes, partner rather than compete"],
            ["RBI issues new note designs", "Low", "Medium", "Care plan covers model updates"],
            ["Battery safety incident", "Low", "High", "Protected cells, certified charger, quality tests on every unit"],
            ["Component price or supply shock", "Medium", "Medium", "Two suppliers per part; buffer stock"],
            ["Team members leave after graduation", "Medium", "High", "Founder agreement with vesting; document all work in the repository"],
        ],
        widths=[1.5, 0.75, 0.65, 2.3],
        caption="Risk register",
    )


def impact(d):
    d.h1("16 Social Impact")
    d.p(
        "Vision-Assist is a **social enterprise**: its success is measured by both revenue and the independence it "
        "gives users. It contributes to several UN Sustainable Development Goals:"
    )
    d.table(
        ["Goal", "Contribution"],
        [
            ["SDG 1: No poverty", "Protects users from losing money through wrong change"],
            ["SDG 8: Decent work and economic growth", "Helps visually impaired vendors and workers handle cash independently"],
            ["SDG 9: Industry, innovation and infrastructure", "Low-cost, made-in-India assistive technology"],
            ["SDG 10: Reduced inequalities", "Equal access to everyday financial tasks for people with disabilities"],
        ],
        widths=[1.8, 3],
        caption="Contribution to the Sustainable Development Goals",
    )
    d.h2("16.1 Impact Measures")
    d.bullets(
        [
            "Number of users and devices in active use.",
            "Share of transactions users complete without help, measured in trials.",
            "User-reported reduction in short-changing incidents.",
            "Number of students in blind schools reached through institutional partners.",
        ]
    )


def roadmap(d):
    d.h1("17 Roadmap and Future Growth")
    d.figure("roadmap", "Startup roadmap", 2.2)
    d.h2("17.1 Product Expansion")
    d.bullets(
        [
            "Recognise several notes at once and say the total (\u201cyou have 650 rupees\u201d).",
            "Coin recognition (\u20b91 to \u20b920).",
            "Reading printed text such as bills and medicine labels on the same glasses.",
            "Multi-language voice output beyond Hindi and English.",
            "Versions for other cash-heavy countries.",
        ]
    )
    d.h2("17.2 Exit Options for Investors")
    d.p(
        "In the long term, value can be realised through acquisition by an assistive-technology or eyewear company, "
        "a strategic investment by a larger player, or continued growth as a profitable social enterprise."
    )


def conclusion(d):
    d.h1("18 Conclusion")
    d.p(
        "Vision-Assist addresses a problem that millions of visually impaired Indians face every day: knowing which "
        "note they are holding. Cash remains central to daily life in India, and the six notes the device "
        "recognises make up about 94% of all notes in circulation. Existing options are either free but awkward to "
        "use (phone apps) or hands-free but far too costly (imported smart glasses)."
    )
    d.p(
        "The team has already built the core AI pipeline and designed the hardware, using parts that cost about "
        "\u20b93,000. At a price of \u20b95,999, the device fits within government aid limits, gives a gross margin of about "
        "45% and can reach operating break-even at about 9,000 units a year. The business model uses NGOs, CSR "
        "programmes and government schemes, which already serve our users, alongside direct sales."
    )
    d.p(
        "The next steps are to complete the prototype, test it with real users, register the company and apply "
        "for incubation and startup grants. With about \u20b950 lakh of mostly non-dilutive funding, Vision-Assist can "
        "grow from a final-year project into a sustainable, made-in-India social enterprise."
    )


def references(d):
    d.h1("19 References")
    d.numbered(
        [
            "Ministry of Health and Family Welfare / PIB. National Blindness and Visual Impairment Survey 2015\u201319 results. "
            "https://pib.gov.in/PressReleasePage.aspx?PRID=1808234",
            "SBI Research (February 2026). Currency in Circulation report. https://sbi.bank.in",
            "Business Standard (May 2026). \u201cStrong preference\u201d for cash use despite digital payments growth: RBI survey. "
            "https://www.business-standard.com",
            "Reserve Bank of India. Banknotes in circulation by denomination. https://rbi.org.in/Scripts/BS_CurrencyCirculationDetails.aspx",
            "Reserve Bank of India. MANI (Mobile Aided Note Identifier). https://rbi.org.in/commonman/English/Scripts/SMSMANI.aspx",
            "IMARC Group. India Assistive Technology Market Report. https://www.imarcgroup.com/india-assistive-technology-market",
            "Emergen Research. Visually Impaired Assistive Technologies Market. https://www.emergenresearch.com",
            "Department of Empowerment of Persons with Disabilities. ADIP Scheme. https://depwd.gov.in/en/adip-scheme/",
            "Torchit. Jyoti AI glasses and impact in Asia. https://mytorchit.com",
            "Industry commentary on smart-glasses prices for blind users (OrCam MyEye, Envision Glasses).",
            "Times of India. AKTU launches Innovation Hub portal and Kalam Patent Centre. https://timesofindia.indiatimes.com",
            "Government of Uttar Pradesh. UP Startup Policy. https://startupmission.up.gov.in",
            "Startup India. Startup India Seed Fund Scheme (SISFS). https://seedfund.startupindia.gov.in",
            "Osterwalder, A., & Pigneur, Y. (2010). Business Model Generation. Wiley.",
            "Maurya, A. (2012). Running Lean. O\u2019Reilly Media.",
            "Government of India. Rights of Persons with Disabilities Act, 2016.",
            "Government of India. Digital Personal Data Protection Act, 2023.",
        ]
    )
