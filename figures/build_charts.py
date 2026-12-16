#!/usr/bin/env python3
"""Two plain charts for encyclopaedias, textbooks and news graphics. Python 3, no packages.

  python figures/build_charts.py

The figures below are copied from the records in data/records/ (record ids next to each row);
tests/test_data.py checks that every figure still appears in the summary of its record.
"""
import os
from xml.sax.saxutils import escape

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "'DejaVu Sans', 'Liberation Sans', Arial, Helvetica, sans-serif"
INK, INK2, GRID = "#202122", "#54595d", "#dcdcdc"
BUYER, SELLER, EITHER = "#1757ac", "#84b9f3", "#9aa7b4"
CAP, NONE = "#257de0", "#c8ced6"
SOURCE = "Data: Taza (taza.ae), uae-emirates-property-rules, CC BY 4.0"

# Fee to register a home sale, % of the price, for a buyer who is not a UAE or GCC national.
SALE = [  # (emirate, buyer %, seller %, either party %, note, record id)
    ("Sharjah", 4, 1, 0, "a further 2% ownership fee for foreigners may apply", "sharjah.fee.sale_registration"),
    ("Dubai", 2, 2, 0, "", "dubai.fee.sale_registration"),
    ("Ras Al Khaimah", 2, 2, 0, "", "ras_al_khaimah.fee.sale_registration"),
    ("Ajman", 3, 0, 0, "plus an ownership fee; minimum AED 3,000", "ajman.fee.sale_registration"),
    ("Abu Dhabi", 1, 1, 0, "split equally unless agreed otherwise", "abu_dhabi.fee.sale_registration"),
    ("Umm Al Quwain", 0, 0, 2, "paid by the seller or the buyer", "umm_al_quwain.fee.sale_registration"),
    ("Fujairah", None, None, None, "not found in an official source", "fujairah.fee.sale_registration"),
]

# Rent rise allowed when a lease is renewed, and the notice to change the rent.
RENT = [  # (emirate, low %, high %, text, notice, record ids)
    ("Abu Dhabi", 0, 0, "0%: frozen since 3 June 2026, until further notice", "2 months (homes)", "abu_dhabi.rent.increase"),
    ("Fujairah", 0, 5, "up to 5% of the last rent", "2 months", "fujairah.rent.increase"),
    ("Dubai", 0, 20, "0 to 20%, by the gap to the rent index", "90 days", "dubai.rent.increase"),
    ("Ajman", 0, 20, "none in the first 3 years, then up to 20%", "2 months", "ajman.rent.increase"),
    ("Sharjah", None, None, "none in the first 3 years, then up to market rent", "none set", "sharjah.rent.increase"),
    ("Ras Al Khaimah", None, None, "no cap in law found", "2 months (standard lease)", "ras_al_khaimah.rent.increase"),
    ("Umm Al Quwain", None, None, "not found in an official source", "not found", "umm_al_quwain.rent.increase"),
]


def t(s):
    return escape(str(s))


def write_if_changed(path, text):
    data = text.encode("utf-8")
    if os.path.exists(path) and open(path, "rb").read() == data:
        print("same   ", os.path.basename(path))
        return
    with open(path, "wb") as f:
        f.write(data)
    print("written", os.path.basename(path), f"{len(data) / 1024:.0f} KB")


def head(W, H, title, desc):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'font-family="{FONT}" fill="{INK}">', f'<title>{t(title)}</title>', f'<desc>{t(desc)}</desc>',
            f'<rect width="{W}" height="{H}" fill="#ffffff"/>']


def sale_fee():
    W, rh, L, T = 1000, 44, 190, 140
    H = T + rh * len(SALE) + 80
    hi = 6
    X = lambda v: L + v / hi * 470
    title = "Fee to register a home sale in the seven emirates"
    out = head(W, H, title, "Registration fee on the sale of a home, as a percentage of the price, for a buyer who "
               "is not a UAE or GCC national, by emirate, as set by each emirate's own rules read in December 2026. "
               "Fixed fees for title deeds and services are left out. " + SOURCE + ".")
    out.append(f'<text x="24" y="36" font-size="22" font-weight="bold">{t(title)}</text>')
    out.append(f'<text x="24" y="62" font-size="14" fill="{INK2}">% of the price, buyer who is not a UAE or GCC '
               f'national · fixed fees left out · rules read in December 2026</text>')
    lx = 24
    for name, col in (("Buyer", BUYER), ("Seller", SELLER), ("Seller or buyer", EITHER)):
        out.append(f'<rect x="{lx}" y="86" width="14" height="14" rx="2" fill="{col}"/>'
                   f'<text x="{lx + 20}" y="98" font-size="13">{name}</text>')
        lx += 40 + len(name) * 8
    bot = T + rh * len(SALE)
    for v in range(0, hi + 1):
        out.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{T - 10}" y2="{bot}" stroke="{GRID}"/>')
        out.append(f'<text x="{X(v):.1f}" y="{bot + 18}" font-size="12" text-anchor="middle" fill="{INK2}">{v}%</text>')
    for i, (em, b, s, e, note, _) in enumerate(SALE):
        y = T + rh * i + 8
        out.append(f'<text x="{L - 14}" y="{y + 18}" font-size="14" text-anchor="end">{t(em)}</text>')
        if b is None:
            out.append(f'<text x="{L + 4}" y="{y + 18}" font-size="13" fill="{INK2}" font-style="italic">{t(note)}</text>')
            continue
        x = L
        for v, col in ((b, BUYER), (s, SELLER), (e, EITHER)):
            if v:
                out.append(f'<rect x="{x:.1f}" y="{y}" width="{X(v) - L:.1f}" height="26" fill="{col}"/>')
                if v >= 1:
                    fill = "#ffffff" if col == BUYER else INK
                    out.append(f'<text x="{x + (X(v) - L) / 2:.1f}" y="{y + 18}" font-size="12.5" text-anchor="middle" '
                               f'fill="{fill}">{v}%</text>')
                x += X(v) - L
        total = b + s + e
        out.append(f'<text x="{x + 10:.1f}" y="{y + 18}" font-size="14" font-weight="bold">{total}%</text>')
        if note:
            out.append(f'<text x="{x + 52:.1f}" y="{y + 18}" font-size="12" fill="{INK2}">{t(note)}</text>')
    out.append(f'<text x="24" y="{H - 34}" font-size="11.5" fill="{INK2}">UAE and GCC buyers pay 2% in Sharjah and '
               f'Ajman. Each figure links to its law or official page in the repository.</text>')
    out.append(f'<text x="{W - 12}" y="{H - 12}" font-size="10" text-anchor="end" fill="{INK2}">{t(SOURCE)}</text>')
    out.append("</svg>")
    write_if_changed(os.path.join(OUT, "UAE_emirates_property_sale_registration_fee.svg"), "\n".join(out) + "\n")


def rent_rise():
    W, rh, L, T = 1000, 48, 190, 150
    H = T + rh * len(RENT) + 84
    hi = 20
    X0, XW = L, 260
    X = lambda v: X0 + v / hi * XW
    NX = 790
    title = "How far rent may rise when a lease is renewed"
    out = head(W, H, title, "Largest rent increase allowed at the renewal of a lease, and the notice a landlord must "
               "give to change the rent, in the seven emirates of the UAE, as set by each emirate's own rules read in "
               "December 2026. " + SOURCE + ".")
    out.append(f'<text x="24" y="36" font-size="22" font-weight="bold">{t(title)}</text>')
    out.append(f'<text x="24" y="62" font-size="14" fill="{INK2}">Largest rise allowed by each emirate\'s rules, and '
               f'the notice to change the rent · rules read in December 2026</text>')
    out.append(f'<text x="{L}" y="{T - 30}" font-size="13" font-weight="bold">Largest rise at renewal</text>')
    out.append(f'<text x="{NX}" y="{T - 30}" font-size="13" font-weight="bold">Notice to change the rent</text>')
    bot = T + rh * len(RENT)
    for v in (0, 5, 10, 15, 20):
        out.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{T - 12}" y2="{bot}" stroke="{GRID}"/>')
        out.append(f'<text x="{X(v):.1f}" y="{bot + 18}" font-size="12" text-anchor="middle" fill="{INK2}">{v}%</text>')
    for i, (em, lo, hi_, text, notice, _) in enumerate(RENT):
        y = T + rh * i + 10
        out.append(f'<text x="{L - 14}" y="{y + 18}" font-size="14" text-anchor="end">{t(em)}</text>')
        if lo is None:
            out.append(f'<rect x="{X0}" y="{y + 4}" width="{XW}" height="20" fill="{NONE}" opacity="0.35"/>')
            out.append(f'<text x="{X0 + 8}" y="{y + 18}" font-size="12.5" fill="{INK2}">{t(text)}</text>')
        else:
            if hi_ == 0:
                out.append(f'<rect x="{X0 - 2}" y="{y}" width="5" height="28" fill="{CAP}"/>')
            else:
                out.append(f'<rect x="{X0}" y="{y}" width="{X(hi_) - X0:.1f}" height="28" fill="{CAP}"/>')
            out.append(f'<text x="{max(X(hi_), X0) + 10:.1f}" y="{y + 18}" font-size="12.5">{t(text)}</text>')
        out.append(f'<text x="{NX}" y="{y + 18}" font-size="13">{t(notice)}</text>')
    out.append(f'<text x="24" y="{H - 34}" font-size="11.5" fill="{INK2}">Dubai\'s 20% applies only when the rent is '
               f'more than 40% below the official index. Each rule links to its law or official page in the repository.</text>')
    out.append(f'<text x="{W - 12}" y="{H - 12}" font-size="10" text-anchor="end" fill="{INK2}">{t(SOURCE)}</text>')
    out.append("</svg>")
    write_if_changed(os.path.join(OUT, "UAE_emirates_rent_increase_at_renewal.svg"), "\n".join(out) + "\n")


if __name__ == "__main__":
    sale_fee()
    rent_rise()
