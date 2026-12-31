"""Business diagrams for the startup report. Numbers mirror startup_content.py."""

from figures import BLUE, FIGURES, GREEN, GREY, INK, ORANGE, Svg


def market_funnel():
    s = Svg(640, 260)
    rows = [
        ("TAM", "People with visual impairment in India", "\u2248 3.5 crore", 600, "#2f5597", "#ffffff"),
        ("SAM", "Blind people in India (0.36% prevalence)", "\u2248 50 lakh", 470, "#9dc3e6", INK),
        ("Target", "Blind smartphone users who handle cash", "\u2248 20 lakh", 340, BLUE, INK),
        ("SOM (3 yrs)", "Devices sold by end of Year 3", "13,500", 210, GREEN, INK),
    ]
    for i, (tag, desc, val, w, fill, col) in enumerate(rows):
        y = 10 + i * 62
        x = (640 - w) / 2
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="54" rx="6" fill="{fill}" stroke="{INK}" stroke-width="1"/>')
        s.text(320, y + 16, f"{tag}: {val}", 12.5, bold=True, color=col)
        s.text(320, y + 37, desc, 10.5, color=col)
    return s.render()


def positioning():
    s = Svg(640, 330)
    x0, y0, x1, y1 = 70, 290, 610, 20
    s.add(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{INK}" marker-end="url(#arr)"/>')
    s.add(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="{INK}" marker-end="url(#arr)"/>')
    s.text(340, 318, "Price to the user  \u2192  (low to high)", 11)
    s.add('<text x="22" y="155" font-size="11" text-anchor="middle" font-family="Carlito" transform="rotate(-90 22 155)">Hands-free and discreet  \u2192</text>')
    pts = [
        (120, 250, "RBI MANI app\n(free, phone in hand)", ORANGE),
        (120, 145, "Tactile marks /\nhelp from others", GREY),
        (330, 120, "Torchit Jyoti\nAI glasses (< USD 200)", BLUE),
        (545, 75, "OrCam / Envision\n(USD 3,000+)", BLUE),
        (215, 60, "Vision-Assist\n(\u20b95,999)", GREEN),
    ]
    for x, y, label, fill in pts:
        r = 30 if "Vision" in label else 22
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{2 if r == 30 else 1}"/>')
        s.text(x, y + r + 18, label, 10, bold="Vision" in label)
    return s.render()


def business_model():
    s = Svg(640, 250)
    s.box(245, 95, 150, 60, "Vision-Assist\n(company)", GREEN, size=12, bold=True)
    nodes = [
        (15, 10, "B2C: users & families\nBuy online / at opticians"),
        (450, 10, "B2G: ADIP, ALIMCO, state\ndisability departments\nBulk tenders (aid up to \u20b915,000)"),
        (15, 175, "B2B2C: NGOs, blind schools,\nCSR programmes\nSponsored distribution"),
        (450, 175, "Banks (accessible banking)\nBranded kits for\nvisually impaired customers"),
    ]
    for x, y, title in nodes:
        s.box(x, y, 175, 64, title, BLUE, size=10)
        left = x < 245
        tx = 245 if left else 395
        ty = 110 if y < 95 else 140
        ex = x + 175 if left else x
        ey = y + 64 if y < 95 else y
        s.line([(tx, ty), (ex, ey)])
    s.text(320, 180, "Revenue: device sale + optional\n\u20b9499/yr care plan", 10, italic=True)
    return s.render()


def revenue_chart():
    s = Svg(640, 290)
    years = ["Year 1", "Year 2", "Year 3"]
    rev = [25, 150, 500]
    cost = [43.75, 172.5, 475]
    x0, y0, x1, y1, ymax = 70, 230, 620, 20, 550
    s.add(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{INK}"/>')
    s.add(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="{INK}"/>')
    for v in range(0, 551, 100):
        y = y0 - (y0 - y1) * v / ymax
        s.add(f'<line x1="{x0 - 4}" y1="{y}" x2="{x1}" y2="{y}" stroke="#d9d9d9" stroke-width="0.6"/>')
        s.text(x0 - 8, y, f"\u20b9{v}L", 10, anchor="end")
    bw = (x1 - x0) / 3
    for i, (yr, r, c) in enumerate(zip(years, rev, cost)):
        bx = x0 + i * bw + 30
        for j, (v, col) in enumerate(((r, "#2f5597"), (c, "#c55a11"))):
            h = (y0 - y1) * v / ymax
            s.add(f'<rect x="{bx + j * 62}" y="{y0 - h:.1f}" width="56" height="{h:.1f}" fill="{col}"/>')
            s.text(bx + j * 62 + 28, y0 - h - 9, f"\u20b9{v:g}L", 10, bold=True)
        s.text(x0 + i * bw + bw / 2, y0 + 15, yr, 11)
    s.add('<rect x="380" y="268" width="12" height="10" fill="#2f5597"/>')
    s.text(397, 273, "Revenue", 10.5, anchor="start")
    s.add('<rect x="470" y="268" width="12" height="10" fill="#c55a11"/>')
    s.text(487, 273, "Total cost (COGS + operating)", 10.5, anchor="start")
    return s.render()


def roadmap():
    s = Svg(640, 170)
    steps = [
        ("Q1", "Working prototype\n+ user trials"),
        ("Q2", "Company + DPIIT\nrecognition, design filing"),
        ("Q3", "Pilot: 100 units with\n2 NGOs / blind schools"),
        ("Q4", "ADIP / ALIMCO\nempanelment"),
        ("Year 2", "Online launch,\nstate tenders"),
        ("Year 3", "10,000 units/yr,\nbreak-even"),
    ]
    w = 96
    for i, (q, t) in enumerate(steps):
        x = 10 + i * (w + 10)
        s.box(x, 20, w, 26, "", "#2f5597")
        s.add(f'<text x="{x + w / 2}" y="33" font-size="11" text-anchor="middle" dominant-baseline="middle" font-family="Carlito" fill="#fff" font-weight="bold">{q}</text>')
        s.box(x, 56, w, 70, t, BLUE, size=10)
        if i < len(steps) - 1:
            s.line([(x + w, 91), (x + w + 10, 91)])
    s.text(320, 150, "Timeline starts after the final-year project prototype is complete", 10, italic=True)
    return s.render()


def value_chain():
    s = Svg(640, 120)
    steps = [("Component\nsourcing (India)", ORANGE), ("3D-printed frame\n+ assembly", ORANGE), ("Firmware flash\n+ QA test", BLUE),
             ("Packaging with\nBraille + audio guide", BLUE), ("Channels: online,\nNGOs, ADIP", GREEN), ("After-sales:\nphone helpline", GREEN)]
    w = 92
    for i, (t, f) in enumerate(steps):
        x = 8 + i * (w + 14)
        s.box(x, 25, w, 62, t, f, size=10)
        if i < len(steps) - 1:
            s.line([(x + w, 56), (x + w + 14, 56)])
    return s.render()


FIGURES.update(
    {
        "market": market_funnel,
        "positioning": positioning,
        "business_model": business_model,
        "revenue": revenue_chart,
        "roadmap": roadmap,
        "value_chain": value_chain,
    }
)
