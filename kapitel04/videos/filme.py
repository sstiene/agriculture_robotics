# -*- coding: utf-8 -*-
"""Film für Kapitel 4: Unsicherheit wächst unter Bäumen und schrumpft mit GNSS.  Bauen: python videos/filme.py (braucht manim, ffmpeg)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from agrarfilm import *


class Unsicherheit(Scene):
    def construct(self):
        x0, x1, y = -6.2, 6.2, 1.2; a, b = -1.9, 2.9
        dach = Rectangle(width=b - a, height=2.6, stroke_width=0, fill_color='#8CC28A', fill_opacity=.35).move_to([(a + b) / 2, y, 0])
        self.add(DashedLine([x0, y, 0], [x1, y, 0], color='#bbbbbb', stroke_width=3), dach, baeume(a + .4, b - .4, y + 1.15, 5), baeume(a + .4, b - .4, y - 1.15, 5))
        self.add(txt(T('freier Himmel', 'open sky'), 24, '#555').move_to([-4.2, 3.05, 0]), txt(T('unter Bäumen', 'under trees'), 24, '#2d6b2b', True).move_to([.5, 3.05, 0]), txt(T('freier Himmel', 'open sky'), 24, '#555').move_to([4.7, 3.05, 0]))
        self.add(Line([x0, -1.95, 0], [x1, -1.95, 0], color='#888', stroke_width=2), txt(T('Unsicherheit der Position', 'position uncertainty'), 22, '#D62728', True).move_to([-4.55, -.5, 0]))
        def var(f):                       # Kalman-Varianz in 1D: Vorhersage immer, Korrektur nur mit GNSS
            v, n = .02, int(f * 240)
            for i in range(n + 1):
                x = x0 + (x1 - x0) * i / 240; v += .0032
                if i % 8 == 0 and not a < x < b: v = v * .012 / (v + .012)
            return v
        t = ValueTracker(0); X = lambda: x0 + (x1 - x0) * t.get_value()
        ell = always_redraw(lambda: Ellipse(width=.9 + 5.2 * var(t.get_value()) ** .5, height=.75 + 2.1 * var(t.get_value()) ** .5, color='#D62728', stroke_width=4, fill_color='#D62728', fill_opacity=.16).move_to([X(), y, 0]))
        m = always_redraw(lambda: mulcher(.85).move_to([X(), y, 0]))
        def kurve():
            n = max(2, int(t.get_value() * 240)); P = [[x0 + (x1 - x0) * i / 240, -1.95 + 2.1 * var(i / 240) ** .5, 0] for i in range(0, n, 2)] + [[X(), -1.95 + 2.1 * var(t.get_value()) ** .5, 0]]
            return VMobject(color='#D62728', stroke_width=5).set_points_as_corners(P)
        k = always_redraw(kurve); self.add(ell, m, k)
        def blitz():
            x = X()
            if a < x < b: return VGroup()
            return VGroup(*[DashedLine([x + d, 3.4, 0], [x, y + .3, 0], color='#2F6FDF', stroke_width=2.5) for d in (-.9, 0, .9)]) if int(t.get_value() * 240) % 8 < 4 else VGroup()
        self.add(always_redraw(blitz))
        s = [txt(T('GNSS korrigiert laufend: Die Ellipse bleibt klein.', 'GNSS corrects continuously: the ellipse stays small.'), 28, '#2F6FDF', True), txt(T('Kein GNSS: Nur Vorhersage, die Unsicherheit wächst.', 'No GNSS: prediction only, uncertainty grows.'), 28, '#D62728', True), txt(T('GNSS ist zurück: Eine Messung genügt, und sie schrumpft.', 'GNSS is back: one reading and it shrinks.'), 28, '#1f9d6b', True)]
        for q in s: q.move_to([0, -2.95, 0])
        fa, fb = (a - x0) / (x1 - x0), (b - x0) / (x1 - x0)
        self.play(FadeIn(s[0]), run_time=.5); self.play(t.animate.set_value(fa), run_time=4, rate_func=linear)
        self.play(FadeOut(s[0]), FadeIn(s[1]), run_time=.4); self.play(t.animate.set_value(fb), run_time=5, rate_func=linear)
        self.play(FadeOut(s[1]), FadeIn(s[2]), run_time=.4); self.play(t.animate.set_value(1), run_time=3.4, rate_func=linear); self.wait(2)


if __name__ == '__main__':
    bauen(__file__, [('Unsicherheit', 'unsicherheit')])
