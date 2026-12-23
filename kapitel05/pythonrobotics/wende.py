# -*- coding: utf-8 -*-
"""Rechnet die Wendewege für das Widget "wende" vor und schreibt ../wende-daten.js.

Planer: Hybrid A* aus PythonRobotics (Atsushi Sakai und Mitwirkende, MIT-Lizenz, siehe LICENSE in diesem Ordner),
https://github.com/AtsushiSakai/PythonRobotics, Stand ef64608 (10.11.2026), Dateien unverändert übernommen.
Nur nötig, wenn Maße oder Kosten geändert werden:  pip install numpy scipy matplotlib && python wende.py
"""
import sys, json, pathlib
H = pathlib.Path(__file__).parent; sys.path[:0] = [str(H / 'HybridAStar'), str(H)]
import matplotlib; matplotlib.use('Agg')
import numpy as np
import car
# Mulcher mit Heckgerät (Beispielwerte): Radstand, Breite, Überstand vorn und hinten ab Hinterachse in m, Lenkwinkel in rad
car.WB, car.W, car.LF, car.LB, car.MAX_STEER = 1.4, 1.4, 1.9, 1.3, .55
import hybrid_a_star as h

def heck(lb):
    car.LB = lb; car.BUBBLE_DIST = (car.LF - lb) / 2; car.BUBBLE_R = h.BUBBLE_R = np.hypot((car.LF + lb) / 2, car.W / 2)
    car.VRX = [car.LF, car.LF, -lb, -lb, car.LF]; car.VRY = [car.W / 2, -car.W / 2, -car.W / 2, car.W / 2, car.W / 2]

h.show_animation = False; h.H_COST = 1.5; h.SB_COST = 6.; h.BACK_COST = 1.5; h.STEER_CHANGE_COST = .5

RA, YE, KRONE = 3.5, 9., .5   # Reihenabstand, letzter Baum (y), Radius des Hindernisses um den Stamm

def plane(vg, n):
    """Weg von Gasse 2 in Gasse 2+n bei Vorgewendebreite vg (ab letztem Baum)."""
    ox, oy = [], []
    for x in np.arange(0, 5 * RA + .1, RA):
        for y in np.arange(0, YE + .1, 1.5):
            for w in np.arange(0, 2 * np.pi, np.pi / 4): ox.append(x + KRONE * np.cos(w)); oy.append(y + KRONE * np.sin(w))
    for x in np.arange(-.5, 5 * RA + .6, .25): ox += [x, x]; oy += [YE + vg, -2.]
    for y in np.arange(-2, YE + vg + .1, .25): ox += [-.5, 5 * RA + .5]; oy += [y, y]
    beste = None
    for xy, yw in ((.5, 10), (.6, 7.5), (.4, 12)):          # mehrere Rasterweiten, bester Weg zählt
        try: p = h.hybrid_a_star_planning([1.5 * RA, 5., np.pi / 2], [(1.5 + n) * RA, 5., -np.pi / 2], ox, oy, xy, np.deg2rad(yw))
        except Exception: p = None
        if not p or not p.x_list or len(p.x_list) < 5: continue
        x, y, a, d = (np.array(q) for q in (p.x_list, p.y_list, p.yaw_list, p.direction_list)); d = d.astype(bool); d[0] = d[1]
        L = np.hypot(np.diff(x), np.diff(y)).sum(); w = int((d[1:] != d[:-1]).sum()); k = L + 4 * w
        if beste is None or k < beste[0]: beste = (k, x, y, a, d, L, w)
    return beste

if __name__ == '__main__':
    A = {}
    for lb, n in ((1.3, 1), (1.3, 2), (.6, 1), (.6, 2)):     # langes und kurzes Heck
        heck(lb); best = None                                          # ein Weg für schmales Vorgewende passt auch in breiteres
        for vg in np.arange(3, 8.1, .5):
            b = plane(vg, n); best = b = min((q for q in (best, b) if q is not None), key=lambda q: q[0], default=None); key = f'{lb:g}|{n}|{vg:g}'
            if b is None: A[key] = None; print(key, 'kein Weg'); continue
            _, x, y, a, d, L, w = b; i = sorted(set(range(0, len(x), 2)) | {len(x) - 1} | set(np.flatnonzero(d[1:] != d[:-1])))
            A[key] = dict(l=round(float(L), 1), w=w, p=[[round(float(x[j]), 2), round(float(y[j]), 2), round(float(np.unwrap(a)[j]), 2), int(d[j])] for j in i]); print(key, round(L, 1), w)
    (H.parent / 'wende-daten.js').write_text('/* Erzeugt von pythonrobotics/wende.py (Hybrid A* aus PythonRobotics, MIT-Lizenz). Nicht von Hand ändern. */\nwindow.WENDE_DATEN = ' + json.dumps(A, separators=(',', ':')) + ';\n', encoding='utf-8')
