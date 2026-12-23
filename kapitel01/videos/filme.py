# -*- coding: utf-8 -*-
"""Manim-Filme für Kapitel 1 (eigene Werke, CC BY 4.0), DE und EN.

Voraussetzung: pip install manim  (dazu ffmpeg im Pfad)
Bauen:         python videos/filme.py            # im Ordner kapitel01, erzeugt videos/NAME.de|en.mp4 und .jpg (Standbild)
Die Zahlen in den Filmen (Spurabweichung, gemähter Anteil, km/h) sind Beispielwerte.
"""
import os, shutil, subprocess, sys
from pathlib import Path
from manim import *

L = os.environ.get('FILM_LANG', 'de')
T = lambda de, en: de if L == 'de' else en
config.pixel_width, config.pixel_height, config.frame_rate = 1280, 640, 30
config.frame_height = 7.0; config.frame_width = 14.0
config.background_color = '#FFFFFF'
INK, HOCH, KURZ, BODEN = '#222222', '#3F8F46', '#C6E0B4', '#EFE6DA'
PH = ['#2F6FDF', '#1f9d6b', '#E67E22', '#8E44AD', '#D62728']
FONT = 'Liberation Sans' if 'Liberation Sans' in Text.font_list() else 'Arial'


def txt(s, size=30, color=INK, bold=False):
    return Text(s, font=FONT, font_size=size, color=color, weight=BOLD if bold else NORMAL)


def mulcher(s=1.0):
    k = RoundedRectangle(width=.95, height=.62, corner_radius=.1, color='#1d4fa8', fill_color='#2F6FDF', fill_opacity=1, stroke_width=2)
    r = VGroup(*[Rectangle(width=.3, height=.13, color='#222', fill_color='#222', fill_opacity=1, stroke_width=0).move_to([a, b, 0]) for a in (-.28, .28) for b in (-.36, .36)])
    m = Rectangle(width=.36, height=.78, color='#b35c0c', fill_color='#E67E22', fill_opacity=1, stroke_width=2).move_to([-.72, 0, 0])
    p = Triangle(color=WHITE, fill_color=WHITE, fill_opacity=1, stroke_width=0).scale(.12).rotate(-PI / 2).move_to([.25, 0, 0])
    return VGroup(m, r, k, p).scale(s)


def streifen(x0, x1, y, n, h=.8):
    b = (x1 - x0) / n
    return VGroup(*[Rectangle(width=b * 1.04, height=h, stroke_width=0, fill_color=HOCH, fill_opacity=1).move_to([x0 + (i + .5) * b, y, 0]) for i in range(n)])


class FahrenArbeiten(Scene):
    """Zwei Mulcher fahren gleich genau, aber nur einer mäht vollständig."""
    def construct(self):
        x0, x1, n = -5.7, 2.7, 60
        Y = [1.55, -1.25]; luecke = (.35, .75)
        kopf = VGroup(txt(T('Fahren', 'Driving'), 25, PH[1], True).move_to([4.35, 3.0, 0]), txt(T('Arbeiten', 'Working'), 25, PH[2], True).move_to([6.05, 3.0, 0]))
        st, ma, zw, zf = [], [], [], []
        t = ValueTracker(0)
        for k, y in enumerate(Y):
            s = streifen(x0, x1, y, n, 1.0); st.append(s); m = mulcher(1.25).move_to([x0 - .1, y, 0]); ma.append(m)
            linie = DashedLine([x0, y, 0], [x1, y, 0], color=WHITE, stroke_width=3, dash_length=.15)
            name = txt(T('Mulcher ', 'Mulcher ') + 'AB'[k], 28, INK, True).next_to([x0, y + .62, 0], UR, buff=.05)
            zf.append(txt('2 cm', 34, PH[1], True).move_to([4.35, y, 0]))
            zw.append(txt(T('0 %', '0%'), 34, PH[2], True).move_to([6.05, y, 0]))
            self.add(s, linie, name)
        unter = VGroup(txt(T('Abweichung', 'deviation'), 20, '#555').move_to([4.35, 2.6, 0]), txt(T('gemäht', 'mown'), 20, '#555').move_to([6.05, 2.6, 0]))
        self.add(kopf, unter, *zf, *zw, *ma)

        def lauf(_):
            f = t.get_value(); x = x0 + f * (x1 - x0)
            for k, y in enumerate(Y):
                ma[k].move_to([x - .1, y, 0]); cut = 0; vorbei = 0
                for i, r in enumerate(st[k]):
                    q = (i + .5) / n
                    if r.get_x() < x - .75 or f >= .999:
                        ok = k == 0 or not (luecke[0] < q < luecke[1])
                        cut += ok; r.set_fill(KURZ if ok else HOCH)
                p = round(100 * cut / n)
                neu = txt(f'{p} %' if L == 'de' else f'{p}%', 34, PH[2] if k == 0 or f < .999 else PH[4], True).move_to([6.05, y, 0]); zw[k].become(neu)
        dummy = Mobject(); dummy.add_updater(lauf); self.add(dummy)
        self.wait(.6)
        stau = txt(T('Mulchwerk verstopft', 'Blades are clogged'), 26, PH[4], True).move_to([-1.1, -.35, 0])
        self.play(t.animate.set_value(.42), run_time=3.4, rate_func=linear)
        self.play(t.animate.set_value(.55), FadeIn(stau), run_time=1.3, rate_func=linear)
        self.play(t.animate.set_value(1), run_time=3.8, rate_func=linear)
        dummy.clear_updaters()
        rahmen = SurroundingRectangle(VGroup(*st[1][int(luecke[0] * n):int(luecke[1] * n)]), color=PH[4], buff=.05, stroke_width=5)
        self.play(Create(rahmen), run_time=.8)
        fazit = txt(T('Beide fahren perfekt. Nur einer arbeitet gut.', 'Both drive perfectly. Only one does good work.'), 34, INK, True).move_to([0, -2.85, 0])
        self.play(FadeIn(fazit, shift=UP * .2), run_time=.8); self.wait(2.5)


class Kreislauf(Scene):
    """Ein Arbeitsgang als Kreislauf: Lücke in Reihe 1, langsamer in Reihe 2."""
    def construct(self):
        N = T(['Planen', 'Fahren', 'Arbeiten', 'Erfassen', 'Anpassen'], ['Plan', 'Drive', 'Work', 'Assess', 'Adapt'])
        C = np.array([-4.75, .4, 0]); seg, lab = [], []
        for i in range(5):
            a = (90 - 72 * i - 34) * DEGREES
            seg.append(AnnularSector(inner_radius=.85, outer_radius=2.15, angle=68 * DEGREES, start_angle=a, color='#E3E7EB', fill_opacity=1, stroke_width=0).shift(C))
            m = (90 - 72 * i) * DEGREES; lab.append(txt(N[i], 20, '#59636d', True).move_to(C + 1.5 * np.array([np.cos(m), np.sin(m), 0])))
        self.add(*seg, *lab)
        x0, x1, n = -1.2, 5.6, 50; Y = [1.5, -.75]; dicht = (.42, .66)
        for y in (2.75, .38, -1.98):
            self.add(*[VGroup(Circle(radius=.36, color='#6FAE6D', fill_color='#8CC28A', fill_opacity=1, stroke_width=1), Dot(radius=.08, color='#8A6A4A')).move_to([x, y, 0]) for x in np.arange(x0 + .4, x1, 1.0)])
        st = [streifen(x0, x1, y, n, 1.05) for y in Y]
        for s in st:
            for i, r in enumerate(s):
                if dicht[0] < (i + .5) / n < dicht[1]: r.set_fill('#246B2E')
        self.add(*st)
        dl = txt(T('dichtes Gras', 'dense grass'), 20, WHITE).move_to([x0 + .54 * (x1 - x0), Y[0], 0]); self.add(dl)
        m = mulcher(1.2).move_to([x0 - .55, Y[0], 0]); self.add(m)
        v = lambda z, c=INK: txt(f'{z} km/h', 25, c, True).move_to(C)
        tempo = v('–', '#888'); self.add(tempo)
        unten = [txt('', 30)]

        def phase(i, s):
            neu = txt(s, 30, PH[i], True).move_to([0, -2.95, 0])
            an = [seg[j].animate.set_color(PH[j] if j == i else '#E3E7EB') for j in range(5)] + [lab[j].animate.set_color(WHITE if j == i else '#59636d') for j in range(5)]
            self.play(*an, FadeOut(unten[0]), FadeIn(neu), run_time=.7); unten[0] = neu

        def fahre(k, a, b, dauer, rueck=False, luecken=True):
            t = ValueTracker(a)
            def up(_):
                f = t.get_value(); q = 1 - f if rueck else f; m.move_to([x0 + q * (x1 - x0) + (.1 if rueck else -.1), Y[k], 0])
                for i, r in enumerate(st[k]):
                    p = (i + .5) / n; weg = (1 - p if rueck else p) < f - .09 or f >= 1.05
                    if weg:
                        ungemaeht = luecken and dicht[0] < p < dicht[1] and i % 5 in (1, 2)
                        r.set_fill('#246B2E' if ungemaeht else KURZ)
            d = Mobject(); d.add_updater(up); self.add(d); self.play(t.animate.set_value(b), run_time=dauer, rate_func=linear); d.clear_updaters(); self.remove(d)

        phase(0, T('Planen: Reihen, Reihenfolge und Tempo festlegen', 'Plan: set rows, order and speed'))
        weg = VMobject(color='#2F6FDF', stroke_width=5).set_points_as_corners([[x0 - .3, Y[0], 0], [x1 + .2, Y[0], 0], [x1 + .2, Y[1], 0], [x0 - .3, Y[1], 0]])
        t5 = v(5); self.play(Create(weg), FadeOut(dl), ReplacementTransform(tempo, t5), run_time=1.8); self.wait(.6); self.play(weg.animate.set_stroke(opacity=.35), run_time=.3); self.bring_to_front(m)
        phase(1, T('Fahren: der geplanten Bahn genau folgen', 'Drive: follow the planned path accurately'))
        fahre(0, 0, .3, 1.8)
        phase(2, T('Arbeiten: mähen, auch wo das Gras dicht steht', 'Work: mow, even where the grass is dense'))
        fahre(0, .3, 1.1, 3.4)
        phase(3, T('Ergebnis erfassen: Die Kamera findet Lücken', 'Assess the result: the camera finds gaps'))
        g = VGroup(*[r for i, r in enumerate(st[0]) if dicht[0] < (i + .5) / n < dicht[1]])
        rot = SurroundingRectangle(g, color=PH[3], buff=.06, stroke_width=6); self.play(Create(rot), run_time=.9); self.wait(1.0)
        phase(4, T('Anpassen: In dichtem Gras langsamer fahren', 'Adapt: drive more slowly in dense grass'))
        t3 = v(3, PH[4]); self.play(ReplacementTransform(t5, t3), run_time=.8); self.play(Indicate(t3, color=PH[4], scale_factor=1.25), run_time=.8)
        self.play(m.animate.move_to([x1 + .2, Y[0], 0]), run_time=.2); self.play(Rotate(m, -PI, about_point=np.array([x1 + .2, (Y[0] + Y[1]) / 2, 0])), run_time=1.2)
        fahre(1, 0, 1.1, 5.0, rueck=True, luecken=False)
        haken = SurroundingRectangle(VGroup(*[r for i, r in enumerate(st[1]) if dicht[0] < (i + .5) / n < dicht[1]]), color=PH[1], buff=.06, stroke_width=6)
        neu = txt(T('Reihe 2 ist lückenlos: Das Ergebnis verbessert die nächste Fahrt.', 'Row 2 has no gaps: the result improves the next pass.'), 30, INK, True).move_to([0, -2.95, 0])
        self.play(Create(haken), FadeOut(unten[0]), FadeIn(neu), *[seg[j].animate.set_color(PH[j]) for j in range(5)], *[lab[j].animate.set_color(WHITE) for j in range(5)], run_time=1.0); self.wait(2.6)


if __name__ == '__main__':
    hier = Path(__file__).resolve().parent; tmp = hier / '_tmp'
    for lang in ('de', 'en'):
        for szene, name in (('FahrenArbeiten', 'fahren-arbeiten'), ('Kreislauf', 'kreislauf')):
            subprocess.run([sys.executable, '-m', 'manim', 'render', '--media_dir', str(tmp), '-o', f'{name}.{lang}', str(Path(__file__).resolve()), szene],
                           env={**os.environ, 'FILM_LANG': lang}, check=True)
            quelle = next(tmp.rglob(f'{name}.{lang}.mp4')); ziel = hier / f'{name}.{lang}.mp4'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(quelle), '-c:v', 'libx264', '-crf', '24', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', str(ziel)], check=True)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-sseof', '-0.2', '-i', str(ziel), '-frames:v', '1', '-q:v', '3', str(ziel.with_suffix('.jpg'))], check=True)
            print('Film:', ziel.name)
    shutil.rmtree(tmp)
