# -*- coding: utf-8 -*-
"""Film für Kapitel 6: Eine Ballenpresse steuert mit TIM den Traktor.  Bauen: python videos/filme.py (braucht manim, ffmpeg)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from agrarfilm import *


def rad(x, r): return VGroup(Circle(radius=r, color='#222', fill_color='#333', fill_opacity=1), Circle(radius=r * .42, color='#ccc', fill_color='#ddd', fill_opacity=1, stroke_width=0)).move_to([x, r, 0])


class Ballenpresse(Scene):
    def construct(self):
        bod = -.95
        self.add(Rectangle(width=14.2, height=.16, stroke_width=0, fill_color='#A98B66', fill_opacity=1).move_to([0, bod - .08, 0]))
        schwad = VGroup(*[Ellipse(width=.5, height=.34, stroke_width=0, fill_color='#D9B65C', fill_opacity=1).move_to([x, bod + .13, 0]) for x in np.arange(-1.5, 13.5, .28)]); self.add(schwad)
        schwad.add_updater(lambda g: [e.set_opacity(0) for e in g if e.get_x() < -1.7])       # die Presse nimmt das Schwad auf
        tr = VGroup(Polygon([-.9, .55, 0], [1.3, .55, 0], [1.3, 1.25, 0], [.1, 1.35, 0], [-.1, 2.3, 0], [-.95, 2.3, 0], color='#1d4fa8', fill_color='#2F6FDF', fill_opacity=1, stroke_width=2), Polygon([-.8, 1.4, 0], [-.05, 1.4, 0], [-.2, 2.15, 0], [-.8, 2.15, 0], stroke_width=0, fill_color='#DCE6F5', fill_opacity=1), rad(-.5, .72), rad(1.0, .45)).shift(np.array([1.7, bod, 0]))
        pr = VGroup(RoundedRectangle(width=2.3, height=1.95, corner_radius=.7, color='#b35c0c', fill_color='#F6D3B3', fill_opacity=1, stroke_width=3).move_to([-1.9, 1.35, 0]), Line([-.8, .75, 0], [1.0, .75, 0], color='#444', stroke_width=7), rad(-1.9, .42)).shift(np.array([0, bod, 0]))
        mitte = np.array([-1.9, bod + 1.35, 0]); f = ValueTracker(.12)
        ball = always_redraw(lambda: Circle(radius=.82 * f.get_value() ** .5, color='#A8842F', fill_color='#D9B65C', fill_opacity=1, stroke_width=2).move_to(mitte))
        self.add(pr, ball, tr)
        self.add(txt(T('Presse', 'Baler'), 26, '#b35c0c', True).move_to([-4.3, bod + 1.5, 0]), txt(T('Traktor', 'Tractor'), 26, '#1d4fa8', True).move_to([4.2, bod + 1.5, 0]))
        tacho = lambda v: txt(f'{v} km/h', 34, '#1d4fa8' if v else '#D62728', True).move_to([4.2, bod + .95, 0]); ta = tacho(8); self.add(ta)
        S = T(['Pressen', 'Stopp', 'Binden', 'Auswerfen', 'Weiter'], ['Bale', 'Stop', 'Wrap', 'Eject', 'Go on']); C = ['#1f9d6b', '#D62728', '#8E44AD', '#E67E22', '#1f9d6b']
        K = VGroup(*[VGroup(RoundedRectangle(width=2.3, height=.7, corner_radius=.12, color='#c3ccd4', fill_color='#EEF1F4', fill_opacity=1, stroke_width=2), txt(s, 24, '#59636d', True)) for s in S]).arrange(RIGHT, buff=.32).move_to([0, 2.95, 0]); self.add(K)
        unten = [txt('', 28)]
        def schritt(i, s, *mit):
            neu = txt(s, 29, INK, True).move_to([0, -2.6, 0]); an = []
            for j in range(5): an += [K[j][0].animate.set_fill(C[j] if j == i else '#EEF1F4').set_stroke(C[j] if j == i else '#c3ccd4'), K[j][1].animate.set_color(WHITE if j == i else '#59636d')]
            self.play(*an, FadeOut(unten[0]), FadeIn(neu), *mit, run_time=.6); unten[0] = neu
        def funk(s):
            p = CurvedArrow([-1.7, bod + 2.55, 0], [1.4, bod + 2.55, 0], angle=-PI / 3, color='#D62728', stroke_width=6); q = txt(s, 25, '#D62728', True).next_to(p, UP, buff=.1).shift(DOWN * .02); self.play(Create(p), FadeIn(q), run_time=.7); return VGroup(p, q)
        schritt(0, T('Der Traktor fährt, der Ballen wächst.', 'The tractor drives, the bale grows.'))
        self.play(f.animate.set_value(1), schwad.animate.shift(LEFT * 3.6), run_time=4, rate_func=linear)
        g = funk(T('„Bitte anhalten!“', '“Please stop!”')); t0 = tacho(0); schritt(1, T('Der Ballen ist voll. Die Presse fordert den Traktor zum Halten auf.', 'The bale is full. The baler asks the tractor to stop.'), ReplacementTransform(ta, t0)); self.wait(1.5); self.play(FadeOut(g), run_time=.3)
        netz = VGroup(*[Line(mitte + .82 * np.array([np.cos(a), np.sin(a), 0]), mitte + .82 * np.array([np.cos(a + 2.5), np.sin(a + 2.5), 0]), color=WHITE, stroke_width=2.5) for a in np.arange(0, TAU, TAU / 14)])
        schritt(2, T('Im Stand wickelt sie das Netz um den Ballen.', 'While stationary it wraps the net around the bale.')); self.play(Create(netz), run_time=1.6)
        schritt(3, T('Die Klappe öffnet sich, der Ballen rollt heraus.', 'The tailgate opens and the bale rolls out.'))
        fest = VGroup(Circle(radius=.82, color='#A8842F', fill_color='#D9B65C', fill_opacity=1, stroke_width=2).move_to(mitte), netz.copy()); self.add(fest); self.remove(netz); f.set_value(.02)
        self.play(fest.animate.move_to([-5.5, bod + .82, 0]).rotate(2.4), run_time=1.7)
        g = funk(T('„Weiterfahren!“', '“Drive on!”')); t8 = tacho(8); schritt(4, T('Mit TIM steuert das Gerät den Traktor, nicht umgekehrt.', 'With TIM the implement controls the tractor, not the reverse.'), ReplacementTransform(t0, t8)); self.play(FadeOut(g), f.animate.set_value(.35), schwad.animate.shift(LEFT * 1.6), fest.animate.shift(LEFT * 1.6), run_time=2.2, rate_func=linear); self.wait(1.8)


if __name__ == '__main__':
    bauen(__file__, [('Ballenpresse', 'ballenpresse')])
