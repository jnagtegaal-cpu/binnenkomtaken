"""Controleert alle weekbladen op printbaarheid: paginaranden, afstand tot snijlijnen, en inhoud die over celgrenzen loopt."""
import json, os, subprocess, sys, tempfile
from PIL import Image
DPI = 100; PX = DPI / 25.4
W_MM, H_MM = 210, 297; STRIP = H_MM / 5; MX = 7
DONKER = 170
RAND = 5.0          # mm vanaf de rand die de printer mogelijk niet haalt
SNIJ = 2.5          # mm vrij rond een snijlijn
def check(pdf, cols, area_top_mm, area_bot_mm):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdftoppm", "-r", str(DPI), "-gray", "-png", pdf, f"{td}/p"], check=True)
        img = Image.open(f"{td}/" + os.listdir(td)[0]).convert("L")
    w, h = img.size; px = img.load()
    cutrows = [i * STRIP for i in range(1, 5)]
    def is_cut(ymm): return any(abs(ymm - c) <= 0.7 for c in cutrows)
    prob = []
    # A + B: randen en snijlijnen (stap 2 px voor snelheid)
    for yy in range(0, h, 2):
        ymm = yy / PX
        if is_cut(ymm): continue
        near_cut = any(abs(ymm - c) < SNIJ for c in cutrows)
        edge_y = ymm < RAND or ymm > H_MM - RAND
        for xx in range(0, w, 2):
            if px[xx, yy] < DONKER:
                xmm = xx / PX
                if edge_y or xmm < RAND or xmm > W_MM - RAND:
                    prob.append(f"te dicht bij papierrand ({xmm:.0f},{ymm:.0f} mm)"); break
                if near_cut:
                    prob.append(f"te dicht bij snijlijn ({xmm:.0f},{ymm:.0f} mm)"); break
        if len(prob) > 3: break
    # C: celgrenzen
    cw = (W_MM - 2 * MX) / cols
    for s in range(5):
        top = s * STRIP; a_top = top + area_top_mm; a_bot = top + STRIP - area_bot_mm
        ch = (a_bot - a_top) / 2
        seps_x = [MX + k * cw for k in range(1, cols)]
        for xs in seps_x:
            for yy in range(int((a_top + 1.5) * PX), int((a_bot - 0.5) * PX)):
                if any(px[int(xs * PX) + d, yy] < DONKER for d in (-1, 0, 1)):
                    prob.append(f"strook {s+1}: iets over de verticale celgrens bij x={xs:.0f} mm"); break
        # D: niets in de strook onder het raster (tussen raster en snijlijn)
        for yy in range(int((a_bot + 0.4) * PX), int((top + STRIP - 0.8) * PX)):
            if any(px[xx, yy] < DONKER for xx in range(int(MX * PX), int((W_MM - MX) * PX), 2)):
                prob.append(f"strook {s+1}: inhoud onder het raster ({yy/PX:.1f} mm)"); break
        # E: niets tussen de kopregel en het raster
        for yy in range(int((top + 8.8) * PX), int((a_top - 0.3) * PX)):
            if any(px[xx, yy] < DONKER for xx in range(int(MX * PX), int((W_MM - MX) * PX), 2)):
                prob.append(f"strook {s+1}: inhoud tegen de kopregel ({yy/PX:.1f} mm)"); break
        ymid = a_top + ch
        for xx in range(int(MX * PX), int((W_MM - MX) * PX)):
            if any(px[xx, int(ymid * PX) + d] < DONKER for d in (-1, 0, 1)):
                prob.append(f"strook {s+1}: iets over de middenlijn bij x={xx/PX:.0f} mm"); break
    return prob

if __name__ == "__main__":
    # Gebruik: python generator/printcontrole.py [vanaf-lesweek]   (standaard: de volgende lesweek)
    HIER = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(HIER)
    sys.path.insert(0, HIER)
    import engine, bouw
    from reportlab.lib.units import mm
    kal = json.load(open(f"{root}/docs/data/kalender.json"))
    lw_of = {w["kw"]: w["lesweek"] for w in kal["weken"] if w.get("lesweek")}
    area_top, area_bot = engine.AREA_TOP / mm, engine.AREA_BOT / mm
    vanaf = int(sys.argv[1]) if len(sys.argv) > 1 else bouw.huidige_lesweek(kal) + 1
    alleen = set(range(vanaf, 41))
    totaal = 0; fout = 0
    for g in range(3, 9):
        for kw, lw in sorted(lw_of.items(), key=lambda t: t[1]):
            if alleen and lw not in alleen: continue
            cols = {**bouw.STANDAARD, **bouw.GROEPEN[g]}["cols"] if not (g == 3 and lw < 14) else 5
            for suf in ("", "-antwoorden"):
                f = f"{root}/docs/groep{g}/week{kw:02d}{suf}.pdf"
                p = check(f, cols, area_top, area_bot); totaal += 1
                if p:
                    fout += 1; print(f"groep {g} week {kw}{suf}: " + " | ".join(p[:3]))
    print(f"{totaal} bladen gecontroleerd (vanaf lesweek {vanaf}), {fout} met opmerkingen")
    sys.exit(1 if fout else 0)
