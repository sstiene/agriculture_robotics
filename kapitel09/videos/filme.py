# -*- coding: utf-8 -*-
"""Film für Kapitel 9: Ein Störfall von der Erkennung bis zum Leitstand.  Bauen: python videos/filme.py (braucht manim, ffmpeg)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from agrarfilm import *


class Stoerfall(Scene):
    def construct(self):
        S = T(['Erkennen', 'Selbst lösen', 'Anhalten', 'Melden', 'Entscheiden'], ['Detect', 'Fix it itself', 'Stop', 'Report', 'Decide']); C = ['#E67E22', '#1f9d6b', '#D62728', '#2F6FDF', '#8E44AD']
        K = VGroup(*[VGroup(RoundedRectangle(width=2.4, height=.7, corner_radius=.12, color='#c3ccd4', fill_color='#EEF1F4', fill_opacity=1, stroke_width=2), txt(s, 23, '#59636d', True)) for s in S]).arrange(RIGHT, buff=.25).move_to([0, 3.0, 0]); self.add(K)
        x0, x1, y, n = -6.5, .6, .95, 44; gras = streifen(x0, x1, y, n, 1.1); self.add(baeume(x0 + .3, x1 - .3, y + 1.05, 7), baeume(x0 + .3, x1 - .3, y - 1.05, 7), gras)
        m = mulcher(1.2).move_to([x0 + .5, y, 0]); self.add(m)
        ax0 = -6.3; self.add(Line([ax0, -2.05, 0], [.6, -2.05, 0], color='#888', stroke_width=2), DashedLine([ax0, -1.0, 0], [.6, -1.0, 0], color='#D62728', stroke_width=2.5))
        self.add(txt(T('Strom', 'Current'), 21, '#C2640F', True).move_to([-1.75, -.62, 0]), txt(T('Drehzahl', 'Rotor speed'), 21, '#2F6FDF', True).move_to([-.3 if L == 'de' else -.2, -.62, 0]))
        leit = RoundedRectangle(width=5.1, height=4.35, corner_radius=.18, color='#9fb3c8', fill_color='#F3F7FE', fill_opacity=1, stroke_width=3).move_to([4.15, .3, 0]); self.add(leit, txt(T('Leitstand', 'Control centre'), 26, '#27496d', True).move_to([4.15, 2.1, 0]))
        M = [('Mulcher 1', '#1f9d6b'), ('Mulcher 2', '#1f9d6b'), ('Mulcher 3', '#1f9d6b')]; lampen = []
        for i, (a, c) in enumerate(M): q = Dot(radius=.13, color=c).move_to([2.2, 1.45 - .5 * i, 0]); lampen.append(q); self.add(q, txt(a, 23, INK).next_to(q, RIGHT, buff=.18))
        t = ValueTracker(0); wert = {'i': .35, 'n': 1.0, 'v': 1.0}; P1, P2 = [], []
        def tick(mob, dt):
            if dt <= 0: return
            z = self.zeit; self.zeit += dt; x = ax0 + z / 19 * 6.8
            z1 = .35 + .02 * np.sin(z * 9) + .015 * np.sin(z * 23)
            i, dr = z1, 1.0
            f = self.modus
            if f == 'stau': k = min(1, (z - self.seit) / 1.0); i, dr = z1 + .85 * k, 1 - .55 * k
            if f == 'zurueck': i, dr = .55, .35
            if f == 'aus': i, dr = 0, 0
            if x < .55: P1.append([x, -2.05 + i * 1.12, 0]); P2.append([x, -2.05 + dr * .92, 0])
            if self.faehrt:
                m.shift(RIGHT * dt * .85)
                for r in gras:
                    if r.get_x() < m.get_x() - .85: r.set_fill(KURZ)
        self.zeit, self.seit, self.modus, self.faehrt = 0, 0, 'ok', True
        d = Mobject(); d.add_updater(tick); k1 = always_redraw(lambda: VMobject(color='#E67E22', stroke_width=5).set_points_as_corners(P1 if len(P1) > 1 else [[ax0, -1.7, 0], [ax0 + .01, -1.7, 0]])); k2 = always_redraw(lambda: VMobject(color='#2F6FDF', stroke_width=5).set_points_as_corners(P2 if len(P2) > 1 else [[ax0, -1.1, 0], [ax0 + .01, -1.1, 0]])); self.add(d, k1, k2)
        unten = [txt('', 28)]
        def schritt(i, s, *mit):
            neu = txt(s, 28, INK if i < 0 else C[i], True).move_to([0, -2.95, 0]); an = []
            for j in range(5): an += [K[j][0].animate.set_fill(C[j] if j == i else '#EEF1F4').set_stroke(C[j] if j == i else '#c3ccd4'), K[j][1].animate.set_color(WHITE if j == i else '#59636d')]
            self.play(*an, FadeOut(unten[0]), FadeIn(neu), *mit, run_time=.5, rate_func=linear); unten[0] = neu
        schritt(-1, T('Alles normal: Der Mulcher arbeitet.', 'All normal: the mulcher is working.')); self.wait(2.3)
        self.modus, self.seit = 'stau', self.zeit; self.wait(.9); self.faehrt = False
        schritt(0, T('Strom steigt, Drehzahl fällt: Verstopfung!', 'Current rises, speed drops: blockage!')); self.wait(1.9)
        self.modus = 'zurueck'; schritt(1, T('Der Mulcher setzt zurück und lässt die Messer rückwärts laufen.', 'The mulcher backs up and runs the blades in reverse.'), m.animate.shift(LEFT * .45)); self.wait(1.6)
        self.modus, self.seit = 'stau', self.zeit - .4; self.play(m.animate.shift(RIGHT * .45), run_time=.6); self.wait(.6)
        self.modus = 'aus'; stopp = VGroup(RegularPolygon(8, color=WHITE, fill_color='#D62728', fill_opacity=1, stroke_width=3).scale(.38), txt('STOP', 16, WHITE, True)).next_to(m, UP, buff=.12)
        schritt(2, T('Zweiter Versuch gescheitert: sicher anhalten, Messer aus.', 'Second attempt failed: stop safely, blades off.'), FadeIn(stopp)); self.wait(1.8)
        karte = VGroup(RoundedRectangle(width=4.6, height=1.65, corner_radius=.12, color='#D62728', fill_color=WHITE, fill_opacity=1, stroke_width=4).move_to([4.15, -.95, 0]), txt(T('Mulcher 2: verstopft', 'Mulcher 2: blocked'), 23, '#D62728', True).move_to([4.15, -.45, 0]), txt(T('Reihe 7, Messer sind aus', 'Row 7, blades are off'), 20, INK).move_to([4.15, -.88, 0]), txt(T('2 Versuche erfolglos', '2 attempts failed'), 20, INK).move_to([4.15, -1.28, 0]))
        funk = DashedLine(m.get_right() + RIGHT * .1, [1.75, .5, 0], color='#2F6FDF', stroke_width=5)
        schritt(3, T('Die Meldung sagt, was los ist und was schon versucht wurde.', 'The message says what is wrong and what has been tried.'), Create(funk), lampen[1].animate.set_color('#D62728'), FadeIn(karte)); self.wait(2.4)
        ent = VGroup(RoundedRectangle(width=4.6, height=.5, corner_radius=.1, color='#8E44AD', fill_color='#8E44AD', fill_opacity=1), txt(T('Ich fahre hin.', 'I will go there.'), 21, WHITE, True)).move_to([4.15, -1.52 - .02, 0])
        schritt(4, T('Der Mensch entscheidet. Die anderen Maschinen arbeiten weiter.', 'The human decides. The other machines keep working.'), FadeOut(karte[3]), FadeIn(ent)); self.wait(2.6); d.clear_updaters()


if __name__ == '__main__':
    bauen(__file__, [('Stoerfall', 'stoerfall')])
