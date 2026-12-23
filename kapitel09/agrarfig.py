# -*- coding: utf-8 -*-
"""Gemeinsame Grundlage der Abbildungen (in allen Kapitelordnern identisch): Farben, Hilfsfunktionen, Kreislauf, Feldroboter-Skizzen.
kreislauf(L, aktiv=[...]): aktiv = Nummern der hervorgehobenen Phasen (0-4). Eigene Werke, DE/EN über Parameter L."""
import functools
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle, Rectangle, FancyBboxPatch, Polygon, Ellipse

plt.rcParams.update({
    'font.family': 'sans-serif', 'font.sans-serif': ['Arial', 'Liberation Sans', 'DejaVu Sans'],
    'font.size': 13, 'svg.fonttype': 'path', 'mathtext.fontset': 'cm',
    'axes.spines.top': False, 'axes.spines.right': False,
})
BLUE, ORANGE, GREEN, RED, GREY, PURPLE, CYAN = '#2F6FDF', '#E67E22', '#1f9d6b', '#D62728', '#888888', '#8E44AD', '#00B0F0'
INK, PALE = '#222222', '#E3E7EB'
PHASE = [BLUE, GREEN, ORANGE, PURPLE, RED]           # Planen, Fahren, Arbeiten, Erfassen, Anpassen


def _show(f):
    @functools.wraps(f)
    def w(*a, **k):
        f(*a, **k); plt.show()
    return w


def _de(L, de, en):
    return de if L == 'de' else en


def phasen(L):
    return _de(L, ['Planen', 'Fahren', 'Arbeiten', 'Ergebnis\nerfassen', 'Anpassen'],
               ['Plan', 'Drive', 'Work', 'Assess\nresult', 'Adapt'])


def _leer(figsize, w, h):
    fig = plt.figure(figsize=figsize)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set(xlim=(0, w), ylim=(0, h)); ax.set_aspect('equal'); ax.axis('off')
    return fig, ax


def _rad(ax, x, y, r): ax.add_patch(Circle((x, y), r, fc='#333', ec='none')); ax.add_patch(Circle((x, y), r * .4, fc='#ddd', ec='none'))


@_show
def kreislauf(L='de', aktiv=(0, 1, 2, 3, 4), mitte=None, figsize=(11.5, 4.7)):
    """Der Kreislauf autonomer Arbeit; aktiv = hervorgehobene Phasen. Für alle Kapitel nutzbar."""
    fig, ax = _leer(figsize, 11.5, 4.7)
    N = phasen(L)
    S = _de(L, ['Auftrag, Route, Parameter', 'lokalisieren, folgen, ausweichen', 'Gerät steuern', 'Qualität messen', 'Parameter und\nPlan nachführen'],
            ['job, route, parameters', 'localise, follow, avoid', 'control the implement', 'measure quality', 'update parameters\nand plan'])
    cx, cy, R = 5.75, 2.32, 2.2
    for i in range(5):
        on, m = i in aktiv, 90 - 72 * i; t = np.radians(m)
        ax.add_patch(Wedge((cx, cy), R, m - 34.3, m + 34.3, width=1.08, color=PHASE[i] if on else PALE))
        ax.text(cx + 1.66 * np.cos(t), cy + 1.66 * np.sin(t), N[i], ha='center', va='center', fontsize=14.5, weight='bold', color='white' if on else '#59636d', linespacing=1.0)
        x, y, ha = (cx + 1.42, cy + 2.08, 'left') if i == 0 else (cx + 2.42 * np.cos(t), cy + 2.42 * np.sin(t), 'left' if np.cos(t) > 0 else 'right')
        ax.text(x, y, S[i], fontsize=15, ha=ha, va='center', color=PHASE[i] if on else '#707a84', weight='bold' if on else 'normal')
        e = np.radians(m - 36)
        ax.annotate('', (cx + .87 * np.cos(e - .22), cy + .87 * np.sin(e - .22)), (cx + .87 * np.cos(e + .22), cy + .87 * np.sin(e + .22)), arrowprops=dict(arrowstyle='-|>', color=GREY, lw=2))
    ax.text(cx, cy, mitte or _de(L, 'Arbeits-\nauftrag', 'Work\ntask'), ha='center', va='center', fontsize=14.5)


def _baum(ax, x, y, s=1.):
    ax.add_patch(Rectangle((x - .13 * s, y), .26 * s, 2.5 * s, fc='#8A6A4A'))
    for a, b, r in ((0, 3.6, 1.15), (-.8, 3.1, .85), (.8, 3.1, .85)): ax.add_patch(Circle((x + a * s, y + b * s), r * s, fc='#8CC28A'))
    for a, b in ((-.7, 3.3), (.3, 3.9), (.9, 3.0), (-.1, 2.9)): ax.add_patch(Circle((x + a * s, y + b * s), .14 * s, fc=RED))


def kasten(ax, x, y, w, h, t, c=BLUE, fs=14, voll=False, unter=None, tc=None):
    """Kasten mit Mittelpunkt x, y; unter = kleinere zweite Zeile."""
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0,rounding_size=.18', fc=c if voll else 'white', ec=c, lw=2.3))
    f = 'white' if voll else (tc or c)
    ax.text(x, y + (h * .17 if unter else 0), t, ha='center', va='center', fontsize=fs, weight='bold', color=f, linespacing=1.08)
    if unter: ax.text(x, y - h * .24, unter, ha='center', va='center', fontsize=fs - 2.3, color='white' if voll else '#444', linespacing=1.05)


def pfeil(ax, a, b, c='#777', lw=2.5, art='-|>', rad=0., ls='-'):
    ax.annotate('', b, a, arrowprops=dict(arrowstyle=art, color=c, lw=lw, ls=ls, connectionstyle=f'arc3,rad={rad}', shrinkA=0, shrinkB=0, mutation_scale=17))


def draufsicht(ax, x, y, s=1., w=0., c=BLUE, geraet=True):
    """Mulcher von oben, Mittelpunkt x, y, Drehung w in Grad (0 = nach rechts)."""
    from matplotlib.transforms import Affine2D
    T = Affine2D().scale(s).rotate_deg(w).translate(x, y) + ax.transData
    if geraet: ax.add_patch(Rectangle((-1.05, -.45), .4, .9, fc=ORANGE, ec='#b35c0c', transform=T, zorder=5))
    for a in (-.32, .32):
        for b in (-.42, .42): ax.add_patch(Rectangle((a - .17, b - .08), .34, .16, fc='#222', transform=T, zorder=5))
    ax.add_patch(FancyBboxPatch((-.55, -.34), 1.1, .68, boxstyle='round,pad=0,rounding_size=.12', fc=c, ec='#1d4fa8', transform=T, zorder=6))
    ax.add_patch(Polygon([(.18, -.13), (.18, .13), (.4, 0)], fc='white', transform=T, zorder=7))


def feldrobotik(ax, art, x, y, s=1., c=BLUE):
    """Die vier Klassen von der Seite (Fahrtrichtung rechts). Farbig ist der Roboter, grau die herkömmliche Technik.
    art: 'traktor', 'traeger', 'spezial', 'anbau'; (x, y) = Bodenmitte."""
    G, GH = '#b4bdc5', '#d9dee3'
    P = lambda p, fc: ax.add_patch(Polygon([(x + a * s, y + b * s) for a, b in p], closed=True, fc=fc, ec=INK, lw=1.4))
    Z = lambda p, lw=3, col=INK: ax.plot([x + a * s for a, _ in p], [y + b * s for _, b in p], color=col, lw=lw, solid_capstyle='round')
    R = lambda a, r: _rad(ax, x + a * s, y + r * s, r * s)
    ax.plot([x - 2.6 * s, x + 2.6 * s], [y, y], color='#8a6d4a', lw=4, zorder=0)
    def geraet(fc):
        Z([(-1.05, .62), (-.55, .62)], 4); P([(-2.3, .3), (-1.05, .3), (-1.05, .85), (-2.3, .85)], fc); [Z([(a, .3), (a - .12, .03)], 3.5) for a in (-2.1, -1.7, -1.3)]
    def kabine(fc):
        P([(-.75, .62), (1.95, .62), (1.95, 1.22), (.45, 1.3), (-.75, 1.3)], fc); P([(-.7, 1.3), (.42, 1.3), (.3, 2.25), (-.55, 2.25)], 'white'); P([(-.68, 2.25), (.45, 2.25), (.45, 2.38), (-.68, 2.38)], fc); R(-.2, .62); R(1.55, .4)
    if art == 'traktor':
        geraet(GH); kabine(c); ax.add_patch(Rectangle((x - .35 * s, y + 2.38 * s), .5 * s, .22 * s, fc='#222'))
    if art == 'traeger':
        geraet(GH); P([(-.6, .5), (1.9, .5), (1.9, 1.25), (1.6, 1.45), (-.6, 1.45)], c); R(-.05, .48); R(1.35, .48); ax.add_patch(Rectangle((x + 1.55 * s, y + 1.45 * s), .3 * s, .25 * s, fc='#222')); Z([(-.3, 1.45), (-.3, 1.8)], 2.5); ax.add_patch(Circle((x - .3 * s, y + 1.85 * s), .1 * s, fc='#222'))
    if art == 'spezial':
        P([(-2.0, 1.75), (2.0, 1.95), (2.0, 2.08), (-2.0, 1.88)], '#27496d'); Z([(-1.4, 1.2), (-1.4, 1.8)]); Z([(1.4, 1.2), (1.4, 1.9)]); P([(-1.9, .95), (1.9, .95), (1.9, 1.25), (-1.9, 1.25)], c); R(-1.55, .38); R(1.55, .38); Z([(-1.55, .5), (-1.55, .95)], 5); Z([(1.55, .5), (1.55, .95)], 5)
        P([(-.75, .55), (.55, .55), (.55, .95), (-.75, .95)], c); [Z([(a, .55), (a - .1, .03)], 3.5) for a in (-.5, -.1, .3)]; ax.add_patch(Rectangle((x + .75 * s, y + .72 * s), .28 * s, .23 * s, fc='#222'))
    if art == 'anbau':
        kabine(G); ax.add_patch(Circle((x - .12 * s, y + 1.85 * s), .17 * s, fc='#e0b08a', ec=INK, lw=1)); P([(-.33, 1.32), (.12, 1.32), (.08, 1.7), (-.3, 1.7)], '#27496d'); geraet(c); ax.add_patch(Rectangle((x - 1.35 * s, y + .85 * s), .28 * s, .24 * s, fc='#222'))
