"""Zapojeni Tang Nano 20K <-> Raspberry Pi Pico jako PDF (3 strany A4 na sirku).
  1. pohled shora, Pico otocene USB dolu (pouzite piny proti Tangu)
  2. pohled zdola (desky otocene jako stranka v knize, USB zustava nahore)
  3. tabulka a postup
Pouziti: python3 -I zapojeni_pdf.py <pracovni_adresar> -> zapojeni_p1..3.svg
         rsvg-convert -f pdf -o zapojeni_tang_pico.pdf zapojeni_p1.svg zapojeni_p2.svg zapojeni_p3.svg
Rozlozeni pinu podle oficialnich obrazku Sipeed (tang_nano_20k_pinlabel.png)
a Raspberry Pi (Pico-R3-A4-Pinout.pdf)."""
import sys, os

OUT = sys.argv[1]
W, H = 1414, 1000  # pomer A4

# Piny v pohledu SHORA s USB nahore, shora dolu.
T_LEFT = ["73", "74", "75", "85", "77", "15", "16", "27", "28", "25",
          "26", "29", "30", "31", "17", "20", "19", "18", "3V3", "GND"]
T_RIGHT = ["5V", "GND", "76", "80", "42", "41", "56", "54", "51", "48",
           "55", "49", "86", "79", "GND", "3V3", "72", "71", "53", "52"]
P_NAME = {1: "GP0", 2: "GP1", 3: "GND", 4: "GP2", 5: "GP3", 6: "GP4", 7: "GP5", 8: "GND", 9: "GP6",
          10: "GP7", 11: "GP8", 12: "GP9", 13: "GND", 14: "GP10", 15: "GP11", 16: "GP12", 17: "GP13",
          18: "GND", 19: "GP14", 20: "GP15", 21: "GP16", 22: "GP17", 23: "GND", 24: "GP18", 25: "GP19",
          26: "GP20", 27: "GP21", 28: "GND", 29: "GP22", 30: "RUN", 31: "GP26", 32: "GP27", 33: "GND",
          34: "GP28", 35: "ADC_VREF", 36: "3V3 OUT", 37: "3V3_EN", 38: "GND", 39: "VSYS", 40: "VBUS"}

# (radek v rade Tangu s 5V, pin Pica, barva, signal)
WIRES = [(0, 40, "#e53935", "5V"), (1, 38, "#212121", "GND"), (4, 21, "#fb8c00", "MISO"),
         (5, 25, "#f9c800", "MOSI"), (6, 22, "#43a047", "CS"), (7, 24, "#1e88e5", "SCK"),
         (8, 29, "#8e24aa", "INT")]

DY = 30
Y0 = 215                     # prvni pin obou desek
TL, TR = 265, 485            # Tang: x leve a prave rady (pohled shora)
PL, PR = 905, 1155           # Pico (otocene USB dolu): x leve rady (21..40) a prave (20..1)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Page:
    """Kresli v souradnicich pohledu shora; mirror=True prevrati vodorovne (pohled zdola)."""

    def __init__(self, title, sub, mirror=False):
        self.m = mirror
        self.s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
                  f'font-family="DejaVu Sans, sans-serif">', f'<rect width="{W}" height="{H}" fill="#fff"/>',
                  f'<text x="{W/2}" y="48" font-size="29" font-weight="bold" text-anchor="middle">{esc(title)}</text>',
                  f'<text x="{W/2}" y="80" font-size="17" text-anchor="middle" fill="#555">{esc(sub)}</text>']

    def X(self, x):
        return W - x if self.m else x

    def rect(self, x, y, w, h, fill, rx=6, extra=""):
        x = W - x - w if self.m else x
        self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>')

    def circle(self, x, y, r, fill, extra=""):
        self.s.append(f'<circle cx="{self.X(x)}" cy="{y}" r="{r}" fill="{fill}" {extra}/>')

    def text(self, x, y, t, size=14, anchor="start", fill="#000", weight="normal", rot=None):
        if self.m and anchor != "middle":
            anchor = "end" if anchor == "start" else "start"
        x = self.X(x)
        tr = f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
        self.s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" '
                      f'font-weight="{weight}"{tr}>{esc(t)}</text>')

    def curve(self, x1, y1, x2, y2, col):
        cx = (x1 + x2) / 2
        d = (f"M{self.X(x1)},{y1} C{self.X(cx)},{y1} {self.X(cx)},{y2} {self.X(x2)},{y2}")
        self.s.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="9"/>')
        self.s.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="5.5"/>')

    def svg(self):
        return "\n".join(self.s + ["</svg>"])


def pin(p, x, y, col=None):
    if col:
        p.circle(x, y, 9, col, 'stroke="#ffd54f" stroke-width="2.5"')
    else:
        p.circle(x, y, 6, "#8a8a8a", 'stroke="#c9a227" stroke-width="1.5"')


def lbl(p, x, y, t, anchor, used, dim):
    p.text(x, y + 5, t, 15 if used else 13, anchor, "#fff" if used else dim, "bold" if used else "normal")


def boards(p, bottom):
    used_t = {w[0]: w for w in WIRES}
    used_p = {w[1]: w for w in WIRES}
    bot_y = Y0 + 19 * DY
    # ----- Tang (USB-C nahore) -----
    top, bot = Y0 - 55, bot_y + 45
    p.rect(230, top, 290, bot - top, "#2b2b2b" if bottom else "#1c1c1c", 16)
    p.rect(335, top - 38, 80, 44, "#c4c4c4", 7, 'stroke="#888"')
    p.text(375, top - 11, "USB-C", 14, "middle", weight="bold")
    p.rect(325, bot - 6, 100, 44, "#9e9e9e", 5, 'stroke="#777"')
    p.text(375, bot + 22, "HDMI", 14, "middle", weight="bold")
    if bottom:
        p.rect(330, top + 2, 90, 120, "#cfd8dc", 6, 'stroke="#90a4ae" stroke-width="2"')
        p.text(375, top + 36, "slot", 13, "middle", "#263238", "bold")
        p.text(375, top + 54, "microSD", 13, "middle", "#263238", "bold")
        p.text(375, top + 80, "karta", 11, "middle", "#263238")
        p.text(375, top + 95, "od USB-C", 11, "middle", "#263238")
        p.text(375, Y0 + 12 * DY, "TANG NANO 20K · zdola", 20, "middle", "#fff", "bold", -90)
    else:
        p.rect(260, top + 10, 34, 22, "#e0e0e0", 4)
        p.text(277, top + 26, "S1", 12, "middle")
        p.rect(456, top + 10, 34, 22, "#e0e0e0", 4)
        p.text(473, top + 26, "S2", 12, "middle")
        p.rect(335, top + 60, 80, 80, "#333", 4, 'stroke="#555"')
        p.text(375, top + 97, "GW2AR-18", 12, "middle", "#ddd")
        p.text(375, top + 114, "FPGA", 12, "middle", "#ddd")
        p.text(375, Y0 + 11 * DY, "TANG NANO 20K", 22, "middle", "#fff", "bold", -90)
    p.text(375, top - 50, "napájení + PC", 13, "middle", "#c62828")
    for i in range(20):
        y = Y0 + i * DY
        pin(p, TL, y)
        lbl(p, TL + 16, y, T_LEFT[i], "start", False, "#9e9e9e")
        w = used_t.get(i)
        pin(p, TR, y, w[2] if w else None)
        lbl(p, TR - 16, y, T_RIGHT[i], "end", bool(w), "#9e9e9e")
    p.text(TR, bot + 58, "řada s 5V", 13, "middle", "#333", "bold")
    p.text(TL, bot + 58, "nic", 13, "middle", "#888")
    # ----- Pico otocene: USB dole -----
    ptop, pbot = Y0 - 40, bot_y + 50
    p.rect(880, ptop, 300, pbot - ptop, "#3a8a3e" if bottom else "#2e7d32", 10)
    p.rect(995, pbot - 6, 70, 38, "#c4c4c4", 6, 'stroke="#888"')
    p.text(1030, pbot + 19, "USB", 13, "middle", weight="bold")
    p.text(1030, pbot + 52, "sem OTG redukce + klávesnice", 13, "middle", "#2e7d32")
    if bottom:
        p.text(1043, Y0 + 9 * DY, "PICO · zdola (popisky GP)", 16, "middle", "#fff", "bold", -90)
    else:
        p.rect(1130, pbot - 30, 22, 16, "#f5f5f5", 3)
        p.text(1124, pbot - 18, "BOOTSEL", 11, "end", "#fff")
        p.text(1043, Y0 + 9 * DY, "RASPBERRY PI PICO", 16, "middle", "#fff", "bold", -90)
    for k in range(20):
        y = Y0 + k * DY
        n = 21 + k                       # leva rada: 21 nahore ... 40 dole u USB
        w = used_p.get(n)
        pin(p, PL, y, w[2] if w else None)
        lbl(p, PL + 16, y, f"{n}  {P_NAME[n]}", "start", bool(w), "#c8e6c9")
        n2 = 20 - k                      # prava rada: 20 nahore ... 1 dole u USB
        pin(p, PR, y)
        lbl(p, PR - 16, y, f"{P_NAME[n2]}  {n2}", "end", False, "#a5d6a7")
    p.text(PL, pbot + 82, "řada s VBUS (21–40)", 13, "middle", "#333", "bold")
    p.text(PR, pbot + 82, "1–20: nic", 13, "middle", "#888")
    # ----- draty -----
    for ti, pp, col, name in WIRES:
        p.curve(TR + 9, Y0 + ti * DY, PL - 9, Y0 + (pp - 21) * DY, col)


def legend(p, note):
    ly = H - 40
    p.text(W / 2 if not p.m else W / 2, ly - 22, note, 15, "middle", "#333")
    for n, (ti, pp, col, name) in enumerate(WIRES):
        x = 110 + n * 180
        p.s.append(f'<rect x="{x}" y="{ly}" width="30" height="14" rx="3" fill="{col}"/>'
                   f'<text x="{x+38}" y="{ly+12}" font-size="14">{name}: {T_RIGHT[ti]} → {pp}</text>')


def page_top():
    p = Page("Zapojení Tang Nano 20K ↔ Pico · pohled SHORA",
             "součástky nahoře · Tang USB-C nahoru, Pico otočené USB dolů · 7 drátů · vše odpojené od napájení")
    boards(p, False)
    legend(p, "Napájení jen jedno: USB-C do Tangu. Pico nikdy nepřipojuj zároveň k PC a k Tangu.")
    return p.svg()


def page_bottom():
    p = Page("Zapojení Tang Nano 20K ↔ Pico · pohled ZDOLA",
             "obě desky otočené jako stránka v knize: USB zůstává nahoře / dole, strany se prohodí",
             mirror=True)
    boards(p, True)
    legend(p, "Zdola má Pico u pinů natištěné popisky (GP16, VBUS …), Tang čísla pinů. Kolíky trčí k tobě.")
    return p.svg()


def page_table():
    p = Page("Tabulka a postup", "kontroluj drát po drátu, odškrtni si ho")
    s = p.s
    rmap = {40: "1. pin od USB", 38: "3. pin od USB", 29: "12. pin od USB", 25: "16. pin od USB",
            24: "17. pin od USB", 22: "19. pin od USB", 21: "20. pin od USB (poslední)"}
    rows = [("", "Signál", "Tang (řada s 5V, od USB-C)", "Pico (řada s VBUS, od USB)", "Pico pin")]
    for ti, pp, col, name in WIRES:
        rows.append((col, name, f"{T_RIGHT[ti]}   ({ti+1}. pin od USB-C)", rmap[pp], f"{pp}  {P_NAME[pp]}"))
    x = [90, 140, 290, 700, 1050]
    y = 145
    for r, row in enumerate(rows):
        hdr = r == 0
        if not hdr:
            s.append(f'<rect x="80" y="{y-28}" width="1250" height="42" fill="{"#f4f4f4" if r % 2 else "#fff"}"/>')
            s.append(f'<rect x="{x[0]}" y="{y-16}" width="34" height="18" rx="3" fill="{row[0]}"/>')
            s.append(f'<rect x="1290" y="{y-18}" width="22" height="22" fill="none" stroke="#333" stroke-width="2"/>')
        for c in range(1, 5):
            s.append(f'<text x="{x[c]}" y="{y}" font-size="{17 if hdr else 19}" font-weight="bold" '
                     f'fill="{"#555" if hdr else "#000"}">{esc(row[c])}</text>')
        y += 46 if hdr else 44
    tips = [
        "Tang: všech 7 drátů je v řadě, která u USB-C začíná 5V a GND (shora je to pravá řada).",
        "Pico: všech 7 drátů je v řadě, která u USB začíná pinem 40 VBUS (shora pravá řada při USB nahoře).",
        "Zdola má Pico u každého pinu popisek (VBUS, GND, GP16…), podle něj se drát kontroluje nejsnáz.",
        "Napájení: jen USB-C do Tangu. Do micro-USB Pica přijde jen OTG redukce s klávesnicí (myš přes hub).",
        "Před zapnutím: zkontroluj, že 5V nevede na žádný jiný pin, a hlavně ne na 3V3.",
        "Po zapnutí: LED0 na Tangu = jádro běží; na HDMI by se mělo objevit menu (F12).",
        "SD karta: slot je na spodní straně Tangu u USB-C. Při stavbě na breadboardu nech tenhle konec přečnívat.",
    ]
    y += 30
    s.append(f'<text x="90" y="{y}" font-size="20" font-weight="bold">Na co dát pozor</text>')
    for t in tips:
        y += 34
        s.append(f'<circle cx="100" cy="{y-6}" r="4" fill="#333"/><text x="115" y="{y}" font-size="17">{esc(t)}</text>')
    y += 45
    s.append(f'<text x="90" y="{y}" font-size="20" font-weight="bold">Na breadboardu (pohled shora)</text>')
    y += 20
    s.append(f'<rect x="90" y="{y}" width="1240" height="110" rx="8" fill="#f1ece0" stroke="#c8bfa8"/>')
    s.append(f'<rect x="60" y="{y+30}" width="70" height="50" rx="6" fill="#c4c4c4"/>'
             f'<text x="95" y="{y+60}" font-size="13" text-anchor="middle" font-weight="bold">USB-C</text>')
    s.append(f'<rect x="130" y="{y+20}" width="380" height="70" rx="8" fill="#1c1c1c"/>'
             f'<text x="320" y="{y+62}" font-size="17" fill="#fff" text-anchor="middle">TANG (USB-C a SD přečnívají ven)</text>')
    s.append(f'<rect x="510" y="{y+30}" width="70" height="50" rx="5" fill="#9e9e9e"/>'
             f'<text x="545" y="{y+60}" font-size="13" text-anchor="middle" font-weight="bold">HDMI</text>')
    s.append(f'<text x="700" y="{y+60}" font-size="14" text-anchor="middle" fill="#777">místo na HDMI kabel</text>')
    s.append(f'<rect x="830" y="{y+25}" width="400" height="60" rx="6" fill="#2e7d32"/>'
             f'<text x="1030" y="{y+61}" font-size="17" fill="#fff" text-anchor="middle">PICO</text>')
    s.append(f'<rect x="1230" y="{y+35}" width="60" height="40" rx="6" fill="#c4c4c4"/>'
             f'<text x="1260" y="{y+60}" font-size="13" text-anchor="middle" font-weight="bold">USB</text>')
    s.append(f'<text x="710" y="{y+135}" font-size="14" text-anchor="middle" fill="#555">'
             f'Breadboard není nutný: s kolíky na obou deskách stačí dráty samice–samice přímo z pinu na pin.</text>')
    return p.svg()


os.makedirs(OUT, exist_ok=True)
for name, fn in (("zapojeni_p1.svg", page_top), ("zapojeni_p2.svg", page_bottom), ("zapojeni_p3.svg", page_table)):
    open(os.path.join(OUT, name), "w").write(fn())
