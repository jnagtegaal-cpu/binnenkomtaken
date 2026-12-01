from engine import *


def g_add10(rng):
    a = rng.randint(1, 9); b = rng.randint(1, 10 - a)
    return sum_item(("a10", a, b), a + b, [f"{a} + {b} =", None])

def g_sub10(rng):
    a = rng.randint(2, 10); b = rng.randint(1, a - 1)
    return sum_item(("s10", a, b), a - b, [f"{a} – {b} =", None])

def g_addsub10(rng):
    return (g_add10 if rng.random() < 0.5 else g_sub10)(rng)

def g_tienplus(rng):
    e = rng.randint(1, 9); v = rng.choice([0, 1, 2])
    if v == 0:
        return sum_item(("tp0", e), 10 + e, ["10 + " + str(e) + " =", None])
    if v == 1:
        return sum_item(("tp1", e), e, [f"{10 + e} = 10 +", None])
    return sum_item(("tp2", e), e, [f"{10 + e} –", None, "= 10"])

def g_teen(rng):
    if rng.random() < 0.5:
        e = rng.randint(1, 8); b = rng.randint(1, 9 - e)
        return sum_item(("tn+", e, b), 10 + e + b, [f"{10 + e} + {b} =", None])
    e = rng.randint(2, 9); b = rng.randint(1, e)
    return sum_item(("tn-", e, b), 10 + e - b, [f"{10 + e} – {b} =", None])

def g_aanvul(rng):
    a = rng.randint(1, 9)
    return sum_item(("av", a), 10 - a, [f"{a} +", None, "= 10"])

def g_van10(rng):
    b = rng.randint(1, 9)
    return sum_item(("v10", b), 10 - b, [f"10 – {b} =", None])

def g_dubbel(rng):
    a = rng.randint(1, 10)
    return sum_item(("du", a), 2 * a, [f"{a} + {a} =", None])

def g_over10(rng):
    a = rng.randint(5, 9); b = rng.randint(11 - a, 9)
    if rng.random() < 0.5: a, b = b, a
    return sum_item(("o10", a, b), a + b, [f"{a} + {b} =", None])

def g_over10min(rng):
    t = rng.randint(11, 17); b = rng.randint(t - 9, 9)
    return sum_item(("o10m", t, b), t - b, [f"{t} – {b} =", None])


# ------------------------------------------------------------------ groot getekend voor groep 3
# Groep 3 heeft 8 opdrachten per strook (4 per rij), dus bredere vakjes. Deze versies tekenen alles groter,
# met grotere invulvakjes en zonder leeswoorden (een pijltje of rondje in plaats van tekst).
import engine as E


def _cw():
    return E.CELL_W


def icoon_terug(c, x, y):
    """Pijl naar links: 'terugtellen'."""
    c.saveState(); c.setStrokeColor(GREY); c.setFillColor(GREY); c.setLineWidth(1.4)
    c.line(x, y, x + 7 * mm, y)
    p = c.beginPath(); p.moveTo(x - 1.2 * mm, y); p.lineTo(x + 1.4 * mm, y + 1.5 * mm); p.lineTo(x + 1.4 * mm, y - 1.5 * mm); p.close()
    c.drawPath(p, stroke=0, fill=1); c.restoreState()


def icoon_rondje(c, x, y):
    """Klein rondje: 'omcirkel het grootste getal'."""
    c.saveState(); c.setStrokeColor(GREY); c.setLineWidth(1.2)
    c.ellipse(x, y - 1.6 * mm, x + 6 * mm, y + 1.8 * mm, stroke=1, fill=0)
    c.setFont(FONTB, 6.5); c.setFillColor(GREY); c.drawCentredString(x + 3 * mm, y - 0.9 * mm, "?")
    c.restoreState()


def b_dobbel(rng):
    n = rng.randint(1, 6)
    def d(c, x, y, ch):
        dice(c, x + 6 * mm, y + (ch - 15 * mm) / 2, n, 15 * mm)
        box(c, x + 28 * mm, y + (ch - E.BH) / 2)
    return Item(("dob", n), n, d)


def b_twodice(rng):
    a, b = rng.randint(1, 6), rng.randint(1, 6)
    def d(c, x, y, ch):
        s_ = 12.5 * mm
        dice(c, x + 3 * mm, y + (ch - s_) / 2, a, s_)
        dice(c, x + 17.5 * mm, y + (ch - s_) / 2, b, s_)
        box(c, x + 34 * mm, y + (ch - E.BH) / 2)
    return Item(("2d", a, b), a + b, d)


def b_tien10(rng):
    n = rng.randint(1, 10)
    def d(c, x, y, ch):
        sp = 5 * mm
        tenframe(c, x + 3 * mm, y + (ch - 2 * sp) / 2, n, sp, 1.9 * mm)
        box(c, x + 32.5 * mm, y + (ch - E.BH) / 2)
    return Item(("t10", n), n, d)


def _two_frames_big(a, b):
    def d(c, x, y, ch):
        sp = 4.3 * mm
        y0 = y + ch - 2 * sp - 1.4 * mm
        tenframe(c, x + 2.8 * mm, y0, a, sp, 1.6 * mm)
        tenframe(c, x + 2.8 * mm + 5 * sp + 1.8 * mm, y0, b, sp, 1.6 * mm)
        box(c, x + (_cw() - E.BW) / 2, y + 0.7 * mm, E.BW, 9 * mm)
    return d


def b_tien20(rng):
    n = rng.randint(11, 20)
    return Item(("t20", n), n, _two_frames_big(10, n - 10))


def b_dubbelbeeld(rng):
    a = rng.randint(2, 10)
    return Item(("db", a), 2 * a, _two_frames_big(a, a))


def b_seq(lo, hi, step, name):
    """Rijtje van drie getallen met één open plek; bij terugtellen een pijltje in plaats van het woord."""
    def g(rng):
        if step > 0:
            s_ = rng.randint(lo, hi - 2)
        else:
            s_ = rng.randint(lo + 2, hi)
        seq = [s_, s_ + step, s_ + 2 * step]
        blank = rng.choice([0, 1, 2])
        parts = []
        for k, v in enumerate(seq):
            parts.append(None if k == blank else str(v))
            if k < 2:
                parts.append(",")
        def d(c, x, y, ch):
            if step < 0:
                icoon_terug(c, x + _cw() / 2 - 3.5 * mm, y + ch - 3.2 * mm)
            text_with_boxes(c, x, y + ch / 2 - 3.2 * mm, parts, 19)
        it = Item((name, s_, blank), seq[blank], d)
        it.seq = (seq, step)
        return it
    return g


def b_cmp(lo, hi, name):
    def g(rng):
        a, b = rng.sample(range(lo, hi + 1), 2)
        def d(c, x, y, ch):
            icoon_rondje(c, x + _cw() / 2 - 3 * mm, y + ch - 3.2 * mm)
            c.setFont(FONTB, 24); c.setFillColor(black)
            c.drawCentredString(x + _cw() * 0.3, y + ch / 2 - 5.5 * mm, str(a))
            c.drawCentredString(x + _cw() * 0.7, y + ch / 2 - 5.5 * mm, str(b))
        def r(c, x, y, ch):
            answer_ring(c, x + _cw() * (0.3 if a > b else 0.7), y + ch / 2 - 2.6 * mm, 15 * mm, 12 * mm)
        return Item((name, a, b), max(a, b), d, ans=[], ans_draw=r, ans_text=f"{max(a, b)} omcirkelen")
    return g


def b_lijn(lo, hi, name):
    """Getallenlijn met een getal bij elke vijf, zodat kinderen hoogstens twee streepjes hoeven te tellen."""
    labels = [v for v in range(lo, hi + 1) if v % 5 == 0]
    def g(rng):
        t = rng.choice([v for v in range(lo + 1, hi) if v not in labels])
        def d(c, x, y, ch):
            L = _cw() - 8 * mm
            x0, yl = x + 4 * mm, y + 5.2 * mm
            c.setLineWidth(1); c.setStrokeColor(black)
            c.line(x0, yl, x0 + L, yl)
            n = hi - lo
            for k in range(n + 1):
                v = lo + k; tx = x0 + L * k / n
                big = v in labels
                c.line(tx, yl - (1.9 if big else 1.2) * mm, tx, yl + (1.9 if big else 1.2) * mm)
            c.setFont(FONTB, 9)
            for v in labels:
                c.drawCentredString(x0 + L * (v - lo) / n, yl - 4.6 * mm, str(v))
            tx = x0 + L * (t - lo) / n
            bx = min(max(tx - E.BW / 2, x + 1 * mm), x + _cw() - E.BW - 1 * mm)
            box(c, bx, yl + 5.4 * mm, E.BW, 9 * mm)
            c.setLineWidth(1); c.line(tx, yl + 5.4 * mm, tx, yl + 2 * mm)
            c.setFillColor(ACCENT); c.circle(tx, yl, 1.2 * mm, stroke=0, fill=1); c.setFillColor(black)
        return Item((name, t), t, d)
    return g


def b_splits(totals, name):
    """Splitsbeen, groot."""
    def g(rng):
        t = rng.choice(totals)
        a = rng.randint(1, t - 1)
        left_known = rng.random() < 0.5
        def d(c, x, y, ch):
            bw, bh = 11 * mm, 8.6 * mm
            cx = x + _cw() / 2
            top_y = y + ch - bh - 0.6 * mm
            by = y + 0.7 * mm
            lx, rx = cx - bw - 2.5 * mm, cx + 2.5 * mm
            c.setLineWidth(1); c.setStrokeColor(black)
            c.line(cx - 2 * mm, top_y, lx + bw / 2, by + bh)
            c.line(cx + 2 * mm, top_y, rx + bw / 2, by + bh)
            for bx, byy, val, bold in ((cx - bw / 2, top_y, str(t), True),
                                       (lx, by, str(a) if left_known else None, False),
                                       (rx, by, None if left_known else str(t - a), False)):
                box(c, bx, byy, bw, bh, ans=(val is None))
                if val is not None:
                    c.setFont(FONTB if bold else FONT, 17); c.setFillColor(black)
                    c.drawCentredString(bx + bw / 2, byy + 2.5 * mm, val)
        return Item((name, t, a, left_known), t - a if left_known else a, d)
    return g


def b_clock(mode):
    """Klok met wijzers, groot. mode: hour | half | mix"""
    def g(rng):
        h = rng.randint(1, 12)
        half = mode == "half" or (mode == "mix" and rng.random() < 0.5)
        ans = h if not half else (h % 12) + 1
        def d(c, x, y, ch):
            r = 10 * mm
            cx, cy = x + 12.5 * mm, y + ch / 2
            c.setLineWidth(1.2); c.setStrokeColor(black)
            c.circle(cx, cy, r, stroke=1, fill=0)
            c.setFont(FONTB, 7.2); c.setFillColor(black)
            for k in range(1, 13):
                a_ = math.radians(90 - k * 30)
                c.drawCentredString(cx + math.cos(a_) * r * 0.76, cy + math.sin(a_) * r * 0.76 - 2.5, str(k))
            hp = (h % 12) + (0.5 if half else 0)
            ah = math.radians(90 - hp * 30); am = math.radians(90 - (180 if half else 0))
            c.setLineWidth(2.2); c.line(cx, cy, cx + math.cos(ah) * r * 0.45, cy + math.sin(ah) * r * 0.45)
            c.setLineWidth(1.3); c.line(cx, cy, cx + math.cos(am) * r * 0.7, cy + math.sin(am) * r * 0.7)
            c.circle(cx, cy, 0.7 * mm, stroke=0, fill=1)
            c.setFont(FONT, 14)
            if half:
                c.drawString(x + 25 * mm, cy - 1.8 * mm, "half")
                box(c, x + 36 * mm, cy - E.BH / 2)
            else:
                box(c, x + 25.5 * mm, cy - E.BH / 2)
                c.drawString(x + 37.5 * mm, cy - 1.8 * mm, "uur")
        return Item(("cl", h, half), ans, d)
    return g


TYPES = {
    "dobbel": (b_dobbel, "dobbelsteenbeelden"),
    "2dob": (b_twodice, "twee dobbelstenen"),
    "tien10": (b_tien10, "tienbeeld tot 10"),
    "tien20": (b_tien20, "tienbeelden tot 20"),
    "dubbelbeeld": (b_dubbelbeeld, "dubbelbeelden"),
    "tel10": (b_seq(0, 10, 1, "tel10"), "telrij tot 10"),
    "tel20": (b_seq(0, 20, 1, "tel20"), "telrij tot 20"),
    "terug10": (b_seq(0, 10, -1, "terug10"), "terugtellen tot 10"),
    "terug20": (b_seq(0, 20, -1, "terug20"), "terugtellen tot 20"),
    "verg10": (b_cmp(0, 10, "verg10"), "vergelijken tot 10"),
    "verg20": (b_cmp(0, 20, "verg20"), "vergelijken tot 20"),
    "lijn10": (b_lijn(0, 10, "lijn10"), "getallenlijn 0–10"),
    "lijn20": (b_lijn(0, 20, "lijn20"), "getallenlijn 0–20"),
    "lijn1020": (b_lijn(10, 20, "lijn1020"), "getallenlijn 10–20"),
    "spl10": (b_splits([10], "spl10"), "splitsen van 10"),
    "splN": (b_splits(list(range(4, 10)), "splN"), "splitsen tot 10"),
    "plus10": (g_add10, "optellen tot 10"),
    "min10": (g_sub10, "aftrekken tot 10"),
    "plusmin10": (g_addsub10, "+ en – tot 10"),
    "tienplus": (g_tienplus, "10 + 4 / 14 – ? = 10"),
    "teen": (g_teen, "15 + 3 / 18 – 3"),
    "aanvul": (g_aanvul, "aanvullen tot 10"),
    "van10": (g_van10, "10 – 4"),
    "dubbel": (g_dubbel, "dubbelsommen"),
    "over10": (g_over10, "+ over het tiental"),
    "over10min": (g_over10min, "– over het tiental"),
    "uur": (b_clock("hour"), "hele uren"),
    "half": (b_clock("half"), "halve uren"),
    "klokmix": (b_clock("mix"), "hele en halve uren"),
}

PLAN = [
    # ---- lesweek 1–13: al geprint en gebruikt, niet meer veranderen (oude opbouw, 10 opdrachten per strook)
    ((1, 2),  "Aantallen en telrij tot 10",        ["dobbel", "tien10", "tel10", "verg10"], []),
    ((3, 4),  "Tellen tot 10 en verder",            ["dobbel", "tien10", "tel20", "terug10"], ["verg10"]),
    ((5, 6),  "Telrij tot 20, terugtellen",         ["tel20", "terug20", "verg20", "lijn10"], ["dobbel", "tien10"]),
    ((7, 8),  "Getallenlijn tot 20, vergelijken",   ["lijn20", "verg20", "terug20", "2dob"], ["dobbel", "tien10", "tel20"]),
    ((9, 10), "Tienbeelden en dubbelbeelden",       ["tien20", "dubbelbeeld", "lijn1020", "spl10"], ["tel20", "terug20", "dobbel"]),
    ((11, 12), "Splitsen van 10, hele uren",        ["spl10", "tien20", "uur", "dubbelbeeld"], ["lijn20", "verg20", "terug20"]),
    ((13, 13), "Splitsen van 10, klok",             ["spl10", "uur", "tien20", "lijn1020"], ["dubbelbeeld", "terug20", "verg20"]),
    # ---- vanaf lesweek 14: een blok later. Op de strook staat alleen wat in de methode al aangeboden is.
    # lesweek 14–16: doelen van blok 2 (tellen en getallen tot 20)
    ((14, 16), "Tellen en getallen tot 20",          ["tel20", "terug20", "verg20", "lijn20"], ["dobbel", "tien10"]),
    # lesweek 17–24: doelen van blok 4 (tien- en dubbelbeelden, splitsen van 10, hele uren)
    ((17, 18), "Tienbeelden, splitsen van 10",       ["tien20", "spl10", "verg20", "tel20"], ["terug20", "dobbel"]),
    ((19, 20), "Splitsen van 10, hele uren",         ["spl10", "uur", "tien20", "dubbelbeeld"], ["lijn20", "terug20"]),
    ((21, 22), "Dubbelbeelden, klok",                ["dubbelbeeld", "uur", "spl10", "lijn1020"], ["tien20", "verg20"]),
    ((23, 24), "Herhaling blok 3–4",                 ["spl10", "uur", "tien20", "dubbelbeeld"], ["lijn20", "terug20"]),
    # lesweek 25–32: doelen van blok 6 (sommen tot 10, tussen 10 en 20, splitsen tot 10, halve uren)
    ((25, 26), "Optellen tot 10, splitsen tot 10",   ["plus10", "splN", "spl10", "tienplus"], ["uur", "tien20"]),
    ((27, 28), "Optellen en aftrekken tot 10",       ["plus10", "min10", "splN", "tienplus"], ["spl10", "dubbelbeeld"]),
    ((29, 30), "Tussen 10 en 20, halve uren",        ["plusmin10", "teen", "half", "tienplus"], ["splN", "uur"]),
    ((31, 32), "Herhaling blok 5–6",                 ["plusmin10", "teen", "splN", "klokmix"], ["tienplus", "spl10"]),
    # lesweek 33–40: doelen van blok 8 (vlot tot 10, aanvullen tot 10, 10 – 4)
    ((33, 34), "Aanvullen tot 10, 10 – 4",           ["aanvul", "van10", "plus10", "min10"], ["teen", "splN"]),
    ((35, 36), "Aanvullen en splitsen vlot",         ["aanvul", "van10", "splN", "plus10"], ["plusmin10", "klokmix"]),
    ((37, 38), "Sommen tot 10 vlot",                 ["plusmin10", "aanvul", "van10", "splN"], ["teen", "spl10"]),
    ((39, 40), "Jaarafsluiting: alles door elkaar",  ["plusmin10", "aanvul", "van10", "teen"], ["splN", "klokmix"]),
]

INTRO = (
    "Eén pagina per schoolweek; bovenaan staat het <b>weeknummer van de kalender</b>. Print per week zoveel pagina's als er "
    "leerlingen zijn, snijd langs de stippellijnen en leg per dag een stapeltje klaar. "
    "Vanaf {w:14} heeft elke strook <b>8 opdrachten</b>, groot getekend: 6 over de focus van de week en 2 herhaling. "
    "<b>Vanaf {w:14} een blok later dan de lijn:</b> kinderen oefenen alleen wat in de methode al is aangeboden. "
    "Dus {w:14-16} de doelen van blok 2, {w:17-24} die van blok 4, {w:25-32} die van blok 6 "
    "en {w:33-40} die van blok 8. "
    "Pijltje naar links = terugtellen; rondje = omcirkel het grootste getal. Bij de klok schrijven kinderen het uur in het vakje."
)
