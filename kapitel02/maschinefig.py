# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 2. Grundlage: agrarfig.py. DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _de, _leer


def _rad(ax, x, y, w=0, l=.75, b=.26):
    t = np.radians(w); c, s = np.cos(t), np.sin(t)
    ax.add_patch(Polygon([(x + a * c - d * s, y + a * s + d * c) for a, d in ((-l / 2, -b / 2), (l / 2, -b / 2), (l / 2, b / 2), (-l / 2, b / 2))], fc='#222', zorder=5))


@_show
def fahrwerke(L='de', figsize=(11.5, 4.6)):
    """Vier Fahrwerke von oben, roter Punkt = Momentanpol."""
    fig, ax = _leer(figsize, 23, 9.2)
    N = _de(L, [('Differentialantrieb', 'dreht auf der Stelle,\nradiert den Boden'), ('Ackermann', 'wie der Traktor,\ngroßer Wenderadius'), ('Allradlenkung', 'halber Radius,\nmehr Mechanik'), ('Raupe', 'wenig Bodendruck,\nradiert beim Wenden')],
            [('Differential drive', 'turns on the spot,\nscrubs the soil'), ('Ackermann', 'like a tractor,\nlarge turning radius'), ('All-wheel steering', 'half the radius,\nmore mechanics'), ('Tracks', 'low soil pressure,\nscrubs when turning')])
    for k, (t, u) in enumerate(N):
        x = 1.75 + 5.75 * k; y = 5.35
        ax.text(x + 1.1, 8.75, t, ha='center', va='center', fontsize=16, weight='bold', color=PHASE[1])
        ax.text(x + 1.1, .75, u, ha='center', va='center', fontsize=13, color='#444')
        ax.add_patch(FancyBboxPatch((x - .55, y - 1.45), 1.1, 2.9, boxstyle='round,pad=0,rounding_size=.2', fc='#DCE6F5', ec=BLUE, lw=2))
        rad = {0: [(y - 1, 90, 90), (y + 1, 90, 90)], 1: [(y - 1, 90, 90), (y + 1, 0, 0)], 2: [(0, 0, 0), (0, 0, 0)], 3: []}[k]
        if k == 3:
            for s in (-1, 1): ax.add_patch(FancyBboxPatch((x + s * .85 - .2, y - 1.5), .4, 3., boxstyle='round,pad=0,rounding_size=.19', fc='#222'))
            P = (x, y)
        elif k == 0:
            for s in (-1, 1):
                for d in (-1, 1): _rad(ax, x + s * .85, y + d, 90)
            P = (x, y)
        else:
            P = (x + 3.0, y - 1) if k == 1 else (x + 1.9, y)
            for s in (-1, 1):
                for d in (-1, 1):
                    a, b = x + s * .85, y + d
                    w = np.degrees(np.arctan2(P[1] - b, P[0] - a)) + 90 if (k == 2 or d == 1) else 90
                    _rad(ax, a, b, w); ax.plot([a, P[0]], [b, P[1]], color=RED, lw=1, ls=':', zorder=1)
        ax.add_patch(Circle(P, .17, fc=RED, ec='white', lw=1.5, zorder=8))
        if k in (1, 2):
            pfeil(ax, (x, y - 1.95 if k == 1 else y - 2.1), (P[0], y - 1.95 if k == 1 else y - 2.1), INK, 1.8, '<|-|>'); ax.text((x + P[0]) / 2, y - 2.55, '$R$', ha='center', va='center', fontsize=18)
        else: ax.annotate('', (x - 1.1, y + 1.75), (x + 1.1, y + 1.75), arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=2.5, connectionstyle='arc3,rad=.45'))
    ax.plot(.55, 2.05, 'o', color=RED, ms=9); ax.text(.95, 2.05, _de(L, 'Momentanpol: Punkt, um den sich die Maschine dreht', 'instantaneous centre: the point the machine turns about'), va='center', fontsize=12.5, color=RED)


@_show
def staerken(L='de', figsize=(11.5, 4.6)):
    """Vor- und Nachteile der vier Fahrwerke: + gut, o mittel, - schwach (eigene Einschätzung)."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2)
    X = [5.7, 8.15, 10.6, 13.05, 15.5]; K = _de(L, ['enges\nWenden', 'Boden beim\nWenden', 'Boden-\ndruck', 'einfach,\ngünstig', 'Position aus\nRadumdrehung'], ['tight\nturning', 'soil when\nturning', 'soil\npressure', 'simple,\ncheap', 'position from\nwheel rotation'])
    for x, k in zip(X, K): ax.text(x, 8.55, k, ha='center', va='center', fontsize=13, weight='bold', linespacing=1.1)
    ax.text(20.0, 8.55, 'passt gut zu' if D else 'suits', ha='center', va='center', fontsize=13, weight='bold')
    Z = [('Differential-\nantrieb', 'Differential\ndrive', '+-o+-', 'kleinen Robotern,\nfesten Wegen', 'small robots,\nfirm tracks'),
         ('Ackermann', 'Ackermann', '-+oo+', 'langen Bahnen,\nbreitem Vorgewende', 'long passes,\nwide headlands'),
         ('Allrad-\nlenkung', 'All-wheel\nsteering', '++o-o', 'engen Reihen\nmit Gras', 'narrow rows\nwith grass'),
         ('Raupe', 'Tracks', '+-+--', 'schwerer Zugarbeit,\nweichem Boden', 'heavy pulling,\nsoft soil')]
    F = {'+': (GREEN, '+'), 'o': ('#E6A700', '○'), '-': (RED, '–')}
    for i, (d, e, w, gd, ge) in enumerate(Z):
        y = 6.75 - 1.75 * i
        ax.add_patch(FancyBboxPatch((.2, y - .78), 22.6, 1.56, boxstyle='round,pad=0,rounding_size=.15', fc='#F5F7F9' if i % 2 == 0 else 'white', ec='none'))
        ax.text(.6, y, d if D else e, va='center', fontsize=15, weight='bold', linespacing=1.1)
        for x, z in zip(X, w):
            c, t = F[z]; ax.add_patch(Circle((x, y), .52, fc=c, ec='none'))
            if t == '+': ax.plot([x - .24, x + .24], [y, y], color='white', lw=3.4); ax.plot([x, x], [y - .24, y + .24], color='white', lw=3.4)
            elif t == '–': ax.plot([x - .24, x + .24], [y, y], color='white', lw=3.4)
            else: ax.add_patch(Circle((x, y), .22, fc='none', ec='white', lw=3))
        ax.text(17.5, y, gd if D else ge, va='center', fontsize=13.8, linespacing=1.15)


@_show
def energiefluss(L='de', figsize=(11.5, 4.3)):
    """Energiefluss im elektrischen Mulcher (Beispielwerte: 100 = Akku)."""
    fig, ax = _leer(figsize, 23, 8.6)
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch
    def band(x0, y0, x1, y1, h, c):
        m = (x0 + x1) / 2
        v = [(x0, y0 + h / 2), (m, y0 + h / 2), (m, y1 + h / 2), (x1, y1 + h / 2), (x1, y1 - h / 2), (m, y1 - h / 2), (m, y0 - h / 2), (x0, y0 - h / 2), (x0, y0 + h / 2)]
        ax.add_patch(PathPatch(Path(v, [1, 4, 4, 4, 2, 4, 4, 4, 79]), fc=c, ec='none', alpha=.75))
    H = 5.; ax.add_patch(Rectangle((.6, 1.8), 1.5, H, fc=BLUE)); ax.text(1.35, 4.3, _de(L, 'Akku\n100 %', 'Battery\n100%'), ha='center', va='center', color='white', fontsize=16, weight='bold')
    T = _de(L, [('Mulchwerk', 65, ORANGE), ('Fahrantrieb', 20, GREEN), ('Rechner, Sensoren', 5, PURPLE), ('Wärme und Verluste', 10, '#8a949d')], [('Blades', 65, ORANGE), ('Traction', 20, GREEN), ('Computer, sensors', 5, PURPLE), ('Heat and losses', 10, '#8a949d')])
    y0 = 1.8 + H; ziel = [5.9, 3.35, 2.0, .8]
    for (t, p, c), z in zip(T, ziel):
        h = H * p / 100; band(2.1, y0 - h / 2, 14.2, z, h, c); y0 -= h
        ax.text(14.6, z, f'{p} %' if L == 'de' else f'{p}%', va='center', fontsize=20, weight='bold', color=c); ax.text(17, z, t, va='center', fontsize=16)
    ax.text(11.5, 8.25, _de(L, 'Beispielwerte für einen elektrischen Mulcher in dichtem Gras', 'Example values for an electric mulcher in dense grass'), ha='center', fontsize=13, color='#555')


@_show
def rechner(L='de', figsize=(11.5, 4.5)):
    fig, ax = _leer(figsize, 23, 9)
    D = L == 'de'
    ax.add_patch(FancyBboxPatch((.3, 3.75), 22.4, 4.9, boxstyle='round,pad=0,rounding_size=.25', fc='#F3F7FE', ec='#c7d6f3', lw=1.5)); ax.text(.7, 8.2, 'Navigation' + (' und Arbeit' if D else ' and work'), fontsize=14, color=BLUE, weight='bold', va='center')
    ax.add_patch(FancyBboxPatch((.3, .3), 22.4, 3.1, boxstyle='round,pad=0,rounding_size=.25', fc='#FDF1F1', ec='#f0b9b9', lw=1.5)); ax.text(.7, 2.95, 'Sicherheit: eigener Weg' if D else 'Safety: a separate path', fontsize=14, color=RED, weight='bold', va='center')
    B = [(2.7, 'Sensoren' if D else 'Sensors', 'Kamera, LiDAR,\nGNSS' if D else 'camera, lidar,\nGNSS', '#5b6874'), (8.3, 'Leistungsrechner' if D else 'Main computer', 'erkennen, planen\n(nicht echtzeitfest)' if D else 'detect, plan\n(not hard real time)', BLUE), (14.3, 'Steuergeräte' if D else 'Controllers', 'regeln in festen\nZeitschritten' if D else 'control in fixed\ntime steps', GREEN), (20.0, 'Aktoren' if D else 'Actuators', 'Räder,\nMulchwerk' if D else 'wheels,\nblades', ORANGE)]
    for x, t, u, c in B: kasten(ax, x, 5.8, 4.3, 2.7, t, c, 15.5, unter=u)
    for a, b in ((4.9, 6.1), (10.5, 12.1), (16.5, 17.8)): pfeil(ax, (a, 5.8), (b, 5.8))
    for x, t, u in ((2.7, 'Schaltleiste,\nNot-Halt' if D else 'Bumper,\nemergency stop', None), (11.3, 'Sicherheitssteuerung' if D else 'Safety controller', None)): kasten(ax, x, 1.5, 4.3 if x < 5 else 6.2, 1.6, t, RED, 14.5)
    pfeil(ax, (4.9, 1.5), (8.1, 1.5), RED, 3.5); ax.plot([14.5, 20.0], [1.5, 1.5], color=RED, lw=3.5); pfeil(ax, (20.0, 1.5), (20.0, 4.4), RED, 3.5); ax.text(17.2, 1.95, 'schaltet Energie ab' if D else 'cuts the power', ha='center', fontsize=13.5, color=RED)


@_show
def ausfall(L='de', figsize=(11.5, 4.2)):
    """Eine Maschine fällt aus: verbleibende Flächenleistung."""
    fig, ax = _leer(figsize, 23, 8.4)
    D = L == 'de'
    for x0, t, n in ((.4, 'Eine große Maschine' if D else 'One large machine', 1), (12.0, 'Acht kleine Roboter' if D else 'Eight small robots', 8)):
        ax.add_patch(Rectangle((x0, 2.35), 10.6, 4.9, fc='#EAF4E4', ec='#9dc089', lw=1.5)); ax.text(x0 + 5.3, 7.85, t, ha='center', va='center', fontsize=17, weight='bold')
        P = [(x0 + 5.6, 4.8, 2.3)] if n == 1 else [(x0 + 1.75 + 2.5 * (i % 4), 6.0 - 2.4 * (i // 4), .95) for i in range(8)]
        for i, (x, y, s) in enumerate(P):
            aus = i == (0 if n == 1 else 5); draufsicht(ax, x, y, s, 0, '#9aa5b1' if aus else BLUE)
            if aus: ax.plot([x - s * .9, x + s * .6], [y - s * .6, y + s * .6], color=RED, lw=5, zorder=9); ax.plot([x - s * .9, x + s * .6], [y + s * .6, y - s * .6], color=RED, lw=5, zorder=9)
        r = 0 if n == 1 else 88
        ax.add_patch(Rectangle((x0, 1.1), 10.6, .75, fc='#e6eaee')); ax.add_patch(Rectangle((x0, 1.1), 10.6 * r / 100, .75, fc=GREEN))
        ax.text(x0 + 5.3, .5, (f'Leistung nach einem Ausfall: {r} %' if D else f'Capacity after one failure: {r}%'), ha='center', va='center', fontsize=15.5, weight='bold', color=RED if r == 0 else '#12734c')


@_show
def aufbau_mulcher(L='de', figsize=(11.5, 4.6)):
    fig, ax = _leer(figsize, 23, 9.2)
    D = L == 'de'
    draufsicht(ax, 12.2, 4.4, 4.6)
    ax.add_patch(Circle((11.0, 5.1), .33, fc=INK, zorder=9)); ax.add_patch(Rectangle((14.0, 3.95), .5, .9, fc=INK, zorder=9)); ax.add_patch(Rectangle((7.55, 5.2), .4, .55, fc=INK, zorder=9)); ax.add_patch(Circle((12.6, 3.4), .33, fc=RED, ec='white', lw=2, zorder=9)); ax.add_patch(Rectangle((10.2, 3.6), 1.4, .75, fc=PURPLE, zorder=9))
    T = [(3.4, 7.9, 'Kamera hinten' if D else 'Rear camera', 'prüft das Mulchbild' if D else 'checks the mown strip', PURPLE, (7.7, 5.5)), (3.4, 4.6, 'Mulchwerk' if D else 'Blades', 'eigener Motor, Strom messbar' if D else 'own motor, current measurable', ORANGE, (7.4, 4.4)), (3.4, 1.3, 'Rechner mit ROS 2' if D else 'Computer with ROS 2', 'erkennt und plant' if D else 'detects and plans', PURPLE, (10.3, 3.75)),
         (12.0, 8.4, 'GNSS-Antenne' if D else 'GNSS antenna', 'Position auf freier Fläche' if D else 'position in the open', GREEN, (11.05, 5.4)), (19.6, 7.4, 'LiDAR und Kamera' if D else 'Lidar and camera', 'Stämme und Hindernisse' if D else 'trunks and obstacles', GREEN, (14.5, 4.6)), (19.6, 4.4, 'Vier Radmotoren' if D else 'Four wheel motors', 'Differentialantrieb' if D else 'differential drive', GREEN, (14.4, 2.6)), (19.6, 1.3, 'Not-Halt' if D else 'Emergency stop', 'trennt die Antriebe' if D else 'disconnects the drives', RED, (12.85, 3.2))]
    for x, y, t, u, c, z in T:
        ax.text(x, y + .32, t, ha='center', va='center', fontsize=15.5, weight='bold', color=c); ax.text(x, y - .35, u, ha='center', va='center', fontsize=12.8, color='#444')
        s = (x + (2.75 if x < 8 else -2.75 if x > 15 else 0), y if x < 8 or x > 15 else y - .7); ax.plot([s[0], z[0]], [s[1], z[1]], color=c, lw=1.8, zorder=10)


@_show
def auftrag(L='de', figsize=(11.5, 4.5)):
    """Der Auftrag: Obstanlage mit Maßen und vier Forderungen."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    ax.add_patch(Rectangle((.3, .3), 11.6, 8.4, fc='#EAF4E4', ec='#7a5a32', lw=5))
    for y in (1.1, 3.3, 5.5, 7.7):
        ax.add_patch(Rectangle((.9, y - .42), 7.9, .84, fc='#D9C9A8')); [(ax.add_patch(Circle((x, y), .5, fc='#7DBB6A')), ax.add_patch(Circle((x, y), .13, fc='#6b4a2b'))) for x in np.arange(1.5, 8.6, 1.35)]
    draufsicht(ax, 3.6, 4.4, 1.05)
    ax.annotate('', (7.3, 3.72), (7.3, 5.08), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=2)); ax.text(7.5, 4.4, '2,5 m' if D else '2.5 m', va='center', fontsize=14, weight='bold')
    ax.annotate('', (8.85, 2.2), (11.75, 2.2), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=2)); ax.text(10.3, 1.5, 'Vorgewende\n6 m' if D else 'headland\n6 m', ha='center', va='center', fontsize=14, weight='bold', linespacing=1.05); ax.text(11.55, 5.4, 'Zaun' if D else 'fence', rotation=90, ha='center', va='center', fontsize=14, color='#7a5a32')
    ax.text(12.9, 8.35, 'Der Betrieb möchte:' if D else 'The farm wants:', va='center', fontsize=17, weight='bold')
    N = [('5 ha Gras an einem Tag mulchen' if D else '5 ha of grass mulched in one day', 'Werkzeug und Energie' if D else 'tool and energy', ORANGE), ('Grasnarbe und Bäume schonen' if D else 'grass cover and trees unharmed', 'Fahrwerk' if D else 'chassis', GREEN), ('kein Fahrer, aber sicheres Anhalten' if D else 'no driver, but a safe stop', 'Rechner und Sicherheit' if D else 'computers and safety', PURPLE), ('Arbeit steht nicht still, wenn etwas ausfällt' if D else 'work goes on if something fails', 'Zahl der Maschinen' if D else 'number of machines', BLUE)]
    for i, (t, u, c) in enumerate(N): y = 7.0 - 1.85 * i; ax.add_patch(Circle((13.5, y), .58, fc=c)); ax.text(13.5, y - .03, str(i + 1), ha='center', va='center', color='white', fontsize=19, weight='bold'); ax.text(14.5, y + .3, t, va='center', fontsize=14.5, weight='bold'); ax.text(14.5, y - .42, u, va='center', fontsize=14, color=c)


@_show
def bauplan(L='de', n=0, figsize=(11.5, 4.6)):
    """Mitwachsender Bauplan: n der sechs Fragen (Unterkapitel 2.2 bis 2.7) sind entschieden; Teil n ist als neu markiert."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2); cx, cy = 5.6, 4.75; G = '#b9c2ca'; GOLD, TEAL = '#B8860B', '#0E7C8B'
    def teil(ab, x, y, w, h, c, r=.12, zo=3):
        da, neu = n >= ab, n == ab
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=c if da else 'white', ec=INK if neu else (c if da else G), lw=3.2 if neu else 2, ls='-' if da else (0, (4, 3)), zorder=zo))
    def text(ab, x, y, t, c, **k): ax.text(x, y, t, ha='center', va='center', fontsize=13, color=c if n >= ab else '#888', zorder=8, **k)
    # Kopfzeile: Klasse und Zahl der Maschinen
    ax.text(cx, 8.75, ('1 × ' if n >= 6 else '') + ('Spezialroboter für 30 ha' if D else 'specialised robot for 30 ha'), ha='center', va='center', fontsize=15, weight='bold', color=BLUE if n >= 6 else INK)
    if n == 0: ax.add_patch(FancyBboxPatch((9.0, 8.5), 1.2, .5, boxstyle='round,pad=0,rounding_size=.2', fc=INK, ec='none')); ax.text(9.6, 8.74, 'neu' if D else 'new', ha='center', va='center', fontsize=12, weight='bold', color='white')
    # Sichtfelder, Räder, Rahmen
    if n >= 2: ax.add_patch(Wedge((9.55, cy), 1.95, -38, 38, fc=TEAL, alpha=.2)); ax.add_patch(Wedge((1.35, cy), 1.15, 140, 220, fc=TEAL, alpha=.2))
    for x in (4.4, 7.6):
        for y in (cy - 2.2, cy + 1.5): teil(3, x, y, 1.5, .7, '#333')
    ax.add_patch(FancyBboxPatch((3.9, cy - 1.5), 5.6, 3.0, boxstyle='round,pad=0,rounding_size=.3', fc='#DCE6F5', ec=INK if n == 0 else '#9DB7DD', lw=3.2 if n == 0 else 2, zorder=2))
    teil(5, 1.6, cy - 2.4, 1.7, 4.8, ORANGE)
    if 1 <= n < 5:   # nur die Breite steht fest
        c = INK if n == 1 else '#777'; ax.annotate('', (2.45, cy - 2.4), (2.45, cy + 2.4), arrowprops=dict(arrowstyle='<|-|>', color=c, lw=2.4 if n == 1 else 1.6), zorder=6); ax.text(2.45, cy, '1,5 m' if D else '1.5 m', ha='center', va='center', fontsize=13, weight='bold', color=c, bbox=dict(fc='white', ec='none', pad=1.5), zorder=7)
    teil(1, 4.35, cy - .8, 1.75, 1.6, '#F2C14E'); teil(4, 6.75, cy + .1, 1.3, .85, PURPLE)
    ax.add_patch(Circle((7.4, cy - .75), .38, fc=RED if n >= 4 else 'white', ec=INK if n == 4 else (RED if n > 4 else G), lw=3 if n == 4 else 2, ls='-' if n >= 4 else (0, (4, 3)), zorder=4))
    teil(2, 9.1, cy - .5, .5, 1.0, TEAL, .08); teil(2, 1.2, cy - .3, .4, .6, TEAL, .08); teil(2, 8.3, cy - .28, .56, .56, TEAL, .28)
    text(1, 5.22, cy, 'Akku' if D else 'battery', INK, weight='bold'); text(4, 7.4, cy + .52, 'PC', 'white', weight='bold')
    text(5, 2.45, cy + 2.8, 'Mulchwerk' if D else 'mower deck', '#C2640F', weight='bold' if n == 5 else 'normal'); text(3, 6.75, cy - 2.6, 'Antrieb und Räder' if D else 'drive and wheels', INK, weight='bold' if n == 3 else 'normal'); text(2, 10.35, cy + 1.75, 'Sensoren' if D else 'sensors', TEAL, weight='bold' if n == 2 else 'normal')
    # Was der Roboter schon kann
    ax.text(.25, .62, 'Kann er schon:' if D else 'It can already:', va='center', fontsize=13, color='#444')
    for i, (ab, t, c) in enumerate(((2, 'sehen' if D else 'see', TEAL), (3, 'fahren' if D else 'drive', GREEN), (4, 'entscheiden' if D else 'decide', PURPLE), (5, 'mulchen' if D else 'mulch', '#C2640F'))):
        da = n >= ab; x = [4.05, 5.75, 7.85, 10.1][i]; w = [1.5, 1.6, 2.3, 1.9][i]
        ax.add_patch(FancyBboxPatch((x - w / 2, .24), w, .76, boxstyle='round,pad=0,rounding_size=.3', fc=c if da else 'white', ec=INK if n == ab else (c if da else G), lw=2.8 if n == ab else 1.6, ls='-' if da else (0, (4, 3)))); ax.text(x, .6, t, ha='center', va='center', fontsize=12.5, weight='bold' if da else 'normal', color='white' if da else '#888')
    N = [('Wie breit, wie viel Energie?' if D else 'How wide, how much energy?', '1,5 m Arbeitsbreite, 10 kWh, Wechselakku' if D else '1.5 m working width, 10 kWh, swappable battery', GOLD), ('Was muss er sehen?' if D else 'What does it have to see?', 'LiDAR, GNSS, Kamera vorn und hinten' if D else 'lidar, GNSS, cameras front and rear', TEAL), ('Wie kommt er um die Bäume?' if D else 'How does it get round the trees?', 'Differentialantrieb, nur sanfte Bögen' if D else 'differential drive, gentle curves only', GREEN), ('Wer denkt, wer hält an?' if D else 'Who thinks, who stops it?', 'getrennte Rechner, eigener Not-Halt' if D else 'separate computers, own emergency stop', PURPLE), ('Welches Mulchwerk?' if D else 'Which mower deck?', 'eigenes Mulchwerk mit eigenem Motor' if D else 'own mower deck with its own motor', '#C2640F'), ('Eine oder mehrere?' if D else 'One or several?', 'ein Mulcher, die Arbeit kann warten' if D else 'one mulcher, the work can wait', BLUE)]
    for i, (f, a, c) in enumerate(N):
        y = 8.38 - 1.51 * i; fertig = i < n; dran = i == n; neu = i == n - 1
        ax.add_patch(FancyBboxPatch((12.1, y - .68), 10.7, 1.36, boxstyle='round,pad=0,rounding_size=.2', fc='#EEF7F1' if neu else ('#FFF8E6' if dran else 'white'), ec=INK if neu else (c if fertig or dran else '#d5dbe0'), lw=3.2 if neu else (2 if fertig or dran else 1.5), ls=(0, (4, 3)) if dran else '-'))
        ax.add_patch(Circle((12.95, y), .47, fc=c if fertig else 'white', ec=c if fertig or dran else G, lw=2.3)); ax.text(12.95, y - .03, '✓' if fertig else str(i + 1), ha='center', va='center', fontsize=15.5, weight='bold', color='white' if fertig else (c if dran else '#999'), family='DejaVu Sans')
        ax.text(13.7, y + (.29 if fertig else 0), f, va='center', fontsize=14.2, weight='bold', color=INK if fertig or dran else '#999')
        if fertig: ax.text(13.7, y - .31, a, va='center', fontsize=12.8, color=c)
        if neu: ax.add_patch(FancyBboxPatch((21.35, y + .08), 1.2, .5, boxstyle='round,pad=0,rounding_size=.2', fc=INK, ec='none')); ax.text(21.95, y + .32, 'neu' if D else 'new', ha='center', va='center', fontsize=12, weight='bold', color='white')
        if dran: ax.text(22.5, y, 'als Nächstes' if D else 'next', ha='right', va='center', fontsize=12.3, color='#8a6400')


@_show
def folgen(L='de', figsize=(11.5, 4.5)):
    """Welche Entscheidung welche spätere Aufgabe nach sich zieht."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    N = [('Eigener Motor am Mulchwerk' if D else 'Separate motor for the blades', 'Strom zeigt die Last: Störungen erkennen' if D else 'current shows the load: detect faults', '6, 9', ORANGE), ('Kleiner Akku zum Tauschen' if D else 'Small swappable battery', 'Laden gehört in den Einsatzplan' if D else 'charging is part of the mission plan', '5', '#B8860B'), ('Differentialantrieb' if D else 'Differential drive', 'Räder rutschen: Position muss gemessen werden' if D else 'wheels slip: position must be measured', '3, 4', GREEN), ('Nur sanfte Bögen' if D else 'Gentle curves only', 'Wenden braucht Platz und einen guten Plan' if D else 'turning needs space and a good plan', '5', GREEN), ('Eigener Weg zum Anhalten' if D else 'Separate path for stopping', 'Sicherheit lässt sich nachweisen' if D else 'safety can be verified', '10', PURPLE), ('Nur eine Maschine' if D else 'Only one machine', 'Ausfall muss schnell auffallen' if D else 'a failure has to be noticed quickly', '9', BLUE)]
    ax.text(4.1, 8.55, 'Entscheidung' if D else 'Decision', ha='center', va='center', fontsize=15, color='#666'); ax.text(14.2, 8.55, 'Folge' if D else 'Consequence', ha='center', va='center', fontsize=15, color='#666'); ax.text(21.6, 8.55, 'Kapitel' if D else 'Chapter', ha='center', va='center', fontsize=15, color='#666')
    for i, (a, b, k, c) in enumerate(N): y = 7.45 - 1.36 * i; kasten(ax, 4.1, y, 7.6, 1.1, a, c, 15, voll=True); pfeil(ax, (8.1, y), (9.0, y), '#999', 2.5); ax.text(9.3, y, b, va='center', fontsize=15); ax.add_patch(Circle((21.6, y), .56, fc='white', ec=c, lw=2.5)); ax.text(21.6, y - .02, k, ha='center', va='center', fontsize=13.5, weight='bold', color=c)


KL = [('traktor', 'Autonomer Traktor', 'Autonomous tractor', BLUE), ('traeger', 'Geräteträger', 'Carrier', GREEN), ('spezial', 'Spezialroboter', 'Specialised robot', PURPLE), ('anbau', 'Robotisches Anbaugerät', 'Robotic implement', ORANGE)]


@_show
def klassenwahl(L='de', figsize=(11.5, 4.6)):
    """Was wird in jeder Klasse selbst konstruiert, und wann ist sie sinnvoll?"""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2); X = [8.0, 10.6, 13.2, 15.8]
    for x, t in zip(X, _de(L, ['Werkzeug', 'Energie', 'Fahrwerk', 'Rechner'], ['Tool', 'Energy', 'Chassis', 'Computers'])): ax.text(x, 8.75, t, ha='center', va='center', fontsize=14, weight='bold')
    ax.text(20.0, 8.75, 'Sinnvoll, wenn …' if D else 'Makes sense if …', ha='center', va='center', fontsize=14, weight='bold')
    F = [(0, 0, 0, 1), (0, 1, 1, 1), (1, 1, 1, 1), (1, 0, 0, 1)]
    U = _de(L, ['ein nachrüstbarer\nTraktor da ist', 'der Betrieb groß\ngenug ist', 'er wenig kostet oder\nviel Arbeit übernimmt', 'ohnehin jemand\nfährt'], ['a tractor that can be\nretrofitted is there', 'the farm is\nlarge enough', 'it is cheap or takes\nover much of the work', 'someone is driving\nanyway'])
    for i, ((a, de, en, c), f, u) in enumerate(zip(KL, F, U)):
        y = 7.3 - 2.05 * i; wahl = i == 2
        ax.add_patch(FancyBboxPatch((.2, y - .93), 22.6, 1.86, boxstyle='round,pad=0,rounding_size=.15', fc='#FFF8E6' if wahl else ('#F5F7F9' if i % 2 == 0 else 'white'), ec=c if wahl else 'none', lw=3))
        feldrobotik(ax, a, 1.6, y - .72, .5, c); ax.text(3.2, y, (de if D else en).replace('Autonomous ', 'Autonomous\n').replace('Robotisches ', 'Robotisches\n').replace('Robotic ', 'Robotic\n').replace('Specialised ', 'Specialised\n'), va='center', fontsize=13.5, weight='bold')
        for x, v in zip(X, f): ax.add_patch(FancyBboxPatch((x - 1.12, y - .42), 2.24, .84, boxstyle='round,pad=0,rounding_size=.15', fc=GREEN if v else '#dfe4e8')); ax.text(x, y - .02, ('selbst' if D else 'own') if v else ('gegeben' if D else 'given'), ha='center', va='center', fontsize=12.5, weight='bold', color='white' if v else '#666')
        ax.text(17.5, y, u, va='center', fontsize=12.8, color='#333', weight='bold' if wahl else 'normal', linespacing=1.15)


@_show
def schnittstellen(L='de', figsize=(11.5, 4.5)):
    """Wo endet das Fahrzeug, wo beginnt das Werkzeug?"""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9); norm = 'genormt: Dreipunkt,\nZapfwelle, ISOBUS' if D else 'standard: three-point\nhitch, PTO, ISOBUS'
    for i, (a, de, en, c) in enumerate(KL):
        y = 7.85 - 2.15 * i; feldrobotik(ax, a, 1.6, y - .72, .5, c); ax.text(3.2, y, de if D else en, va='center', fontsize=13.5, weight='bold'); g = '#7b8791'
        if a == 'spezial':
            ax.add_patch(FancyBboxPatch((8.4, y - .8), 14.2, 1.6, boxstyle='round,pad=0,rounding_size=.2', fc=c)); ax.text(15.5, y, 'ein System: Fahren und Werkzeug teilen sich die Rechner' if D else 'one system: driving and tool share the computers', ha='center', va='center', color='white', fontsize=14, weight='bold')
        else:
            kasten(ax, 10.4, y, 4.0, 1.6, 'Fahrzeug' if D else 'Vehicle', c if a != 'anbau' else g, 14.5, voll=True); kasten(ax, 20.6, y, 4.0, 1.6, ('Gerät mit Rechner' if D else 'smart implement') if a == 'anbau' else ('Gerät' if D else 'Implement'), c if a == 'anbau' else g, 14 if a == 'anbau' else 14.5, voll=True); pfeil(ax, (12.6, y - .55), (18.4, y - .55), INK, 2.6, '<|-|>'); ax.text(15.5, y + .3, norm, ha='center', va='center', fontsize=12.8, linespacing=1.15)


@_show
def standardgeraet(L='de', figsize=(11.5, 4.5)):
    """Standardmulcher am Dreipunkt oder eigenes Mulchwerk: Was kostet welcher Weg?"""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    W = [('Standardmulcher anbauen' if D else 'Attach a standard mulcher', BLUE, 'fertig zu kaufen:\n341 kg, rund 2.450 €' if D else 'ready to buy:\n341 kg, about €2,450',
          _de(L, ['Dreipunkt und\nZapfwelle', 'Gegengewicht,\nstabiler Rahmen', 'Roboter wird\nschwer'], ['three-point\nhitch and PTO', 'counterweight,\nstronger frame', 'robot becomes\nheavy'])),
         ('Eigenes Mulchwerk entwickeln' if D else 'Develop your own mower deck', PURPLE, 'leicht und genau\nabgestimmt' if D else 'light and\nprecisely matched',
          _de(L, ['passt nur an\ndiesen Roboter', 'Entwicklung für\nwenige Stück', 'Roboter wird\nteuer'], ['fits only\nthis robot', 'development for\na few units', 'robot becomes\nexpensive']))]
    for i, (t, c, plus, K) in enumerate(W):
        x0 = .2 + 11.6 * i
        ax.add_patch(FancyBboxPatch((x0, .2), 11.0, 8.6, boxstyle='round,pad=0,rounding_size=.25', fc='#F7F9FB', ec='#d5dbe0', lw=1.5))
        ax.text(x0 + 5.5, 8.15, t, ha='center', va='center', fontsize=17, weight='bold', color=c)
        x, y, s = x0 + 3.75, 3.7, 1.3
        if i == 0:
            feldrobotik(ax, 'traeger', x, y, s, PURPLE)
            for p in (((-1.15, .85), (-.6, 1.2)), ((-1.15, .5), (-.6, .62))): ax.plot([x + a * s for a, _ in p], [y + b * s for _, b in p], color=RED, lw=5, solid_capstyle='round', zorder=6)
            ax.text(x - 1.25 * s, y + (1.75 if D else 1.86) * s, 'Dreipunkt' if D else 'three-point\nhitch', ha='center', va='center', fontsize=13, weight='bold', color=RED); ax.plot([x - 1.0 * s, x - .88 * s], [y + 1.58 * s, y + 1.1 * s], color=RED, lw=1.5)
            ax.add_patch(Rectangle((x + 1.9 * s, y + .55 * s), .42 * s, .6 * s, fc='#444', ec=INK, lw=1.4))
            ax.text(x + 1.75 * s, y + 1.95 * s, 'Gegengewicht' if D else 'counterweight', ha='center', va='center', fontsize=13, weight='bold', color='#444'); ax.plot([x + 2.1 * s, x + 2.1 * s], [y + 1.78 * s, y + 1.2 * s], color='#444', lw=1.5)
        else: feldrobotik(ax, 'spezial', x, y, s, PURPLE)
        ax.text(x0 + 9.05, 5.35, '✓', ha='center', va='center', fontsize=22, weight='bold', color=GREEN, family='DejaVu Sans'); ax.text(x0 + 9.05, 4.35, plus, ha='center', va='center', fontsize=13, color='#12734c', weight='bold', linespacing=1.2)
        for j, k in enumerate(K):
            kasten(ax, x0 + 1.9 + 3.6 * j, 1.7, 3.2, 1.7, k, RED if j == 2 else '#5b6874', 12.5, voll=j == 2)
            if j: pfeil(ax, (x0 + 1.9 + 3.6 * j - 2.0, 1.7), (x0 + 1.9 + 3.6 * j - 1.6, 1.7), '#777', 2.2)


@_show
def sensorplatz(L='de', figsize=(11.5, 4.6)):
    """Mulcher von der Seite: Einbauort und Blickrichtung der Sensoren."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2); ax.set_ylim(-.4, 8.8); b = 1.35
    ax.add_patch(Rectangle((0, b - .12), 23, .12, fc='#8a6d4a'))
    for x in np.arange(15.6, 22.9, .22): ax.plot([x, x + .07 * np.sin(5 * x)], [b, b + .55 + .13 * np.sin(9 * x)], color='#7DBB6A', lw=2)
    for x in np.arange(.2, 6.4, .22): ax.plot([x, x], [b, b + .13], color='#7DBB6A', lw=2)
    ax.add_patch(Polygon([(14.55, 5.35), (22.9, 4.45), (22.9, b), (15.9, b)], fc=BLUE, alpha=.15)); ax.add_patch(Polygon([(14.9, 3.5), (22.9, 3.95), (22.9, 3.05)], fc=GREEN, alpha=.35)); ax.add_patch(Polygon([(6.75, 4.0), (2.6, b), (5.9, b)], fc=PURPLE, alpha=.25))
    ax.add_patch(Rectangle((20.7, b), .5, 5.0, fc='#8A6A4A', ec='none', zorder=1))
    ax.add_patch(FancyBboxPatch((6.7, 1.75), 2.0, 1.25, boxstyle='round,pad=0,rounding_size=.12', fc=ORANGE, ec='#b35c0c', lw=1.5)); ax.plot([8.7, 9.3], [2.5, 2.7], color=INK, lw=5)
    ax.plot([6.75, 7.4], [4.0, 3.0], color=INK, lw=3)
    ax.add_patch(FancyBboxPatch((9.0, 2.3), 5.7, 1.65, boxstyle='round,pad=0,rounding_size=.25', fc='#DCE6F5', ec=BLUE, lw=2.2))
    for x in (10.2, 13.5): ax.add_patch(Circle((x, b + .8), .8, fc='#333', zorder=4)); ax.add_patch(Circle((x, b + .8), .32, fc='#ddd', zorder=4))
    ax.plot([11.0, 11.0], [3.95, 6.0], color=INK, lw=3); ax.plot([14.4, 14.4], [3.9, 5.3], color=INK, lw=3)
    ax.add_patch(Ellipse((11.0, 6.1), .95, .35, fc=INK)); ax.add_patch(Rectangle((14.1, 5.15), .62, .42, angle=-8, fc=INK)); ax.add_patch(Rectangle((14.55, 3.25), .5, .5, fc='#12734c', ec=INK)); ax.add_patch(Rectangle((6.45, 3.85), .55, .4, angle=20, fc=PURPLE, ec=INK)); ax.add_patch(Rectangle((11.6, 2.95), .55, .4, fc='#B8860B', ec=INK, zorder=5)); ax.add_patch(Rectangle((14.75, 1.95), .28, .95, fc=RED, ec=INK, zorder=5)); ax.add_patch(Circle((7.7, 2.4), .24, fc='white', ec=INK, lw=1.5))
    T = _de(L, [('GNSS-Antenne', 'ganz oben, freie Sicht zum Himmel'), ('Frontkamera', 'erhöht, leicht nach unten geneigt'), ('LiDAR', 'über dem Gras,\nauf Stammhöhe'), ('Rückkamera', 'Blick auf das Ergebnis,\nvor Halmen geschützt'), ('Strom, Drehzahl', 'direkt im Antrieb'), ('IMU', 'fest am Rahmen, weit weg vom Mulchwerk'), ('Schaltleiste', 'ganz vorn, für den toten Winkel')],
            [('GNSS antenna', 'at the very top, clear view of the sky'), ('Front camera', 'raised, tilted slightly downwards'), ('Lidar', 'above the grass,\nat trunk height'), ('Rear camera', 'looks at the result,\nshielded from grass'), ('Current, speed', 'inside the drive'), ('IMU', 'fixed to the frame, far from the blades'), ('Bumper switch', 'at the very front, for the blind spot')])
    P = [(8.3, 8.35, INK, (11.0, 6.3), (8.9, 7.45)), (17.3, 8.35, BLUE, (14.5, 5.65), (16.2, 7.45)), (18.2, 6.3, '#12734c', (15.0, 3.7), (16.7, 5.7)), (3.0, 6.1, PURPLE, (6.5, 4.15), (4.9, 4.95)), (3.0, .35, '#B35C0C', (7.6, 2.15), (4.9, .6)), (10.7, .35, '#8a6400', (11.87, 2.95), (11.2, .85)), (18.6, .35, RED, (14.95, 1.95), (16.9, .65))]
    for (t, u), (x, y, c, z, a) in zip(T, P):
        n = u.count('\n'); ax.plot([a[0], z[0]], [a[1], z[1]], color=c, lw=1.8, zorder=6)
        ax.text(x, y + .22, t, ha='center', va='center', fontsize=15, weight='bold', color=c, zorder=9); ax.text(x, y - .42 - .22 * n, u, ha='center', va='center', fontsize=12.3, color='#444', linespacing=1.1, zorder=9)


@_show
def zeitfenster(L='de', figsize=(11.5, 4.4)):
    """Wie viele Arbeitstage stehen zur Verfügung, wie viele braucht ein Roboter für 30 ha (6 Tage zu 5 ha)?"""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.8)
    def reihe(y, titel, unter, art, urteil, c):
        ax.text(.3, y + 1.75, titel, va='center', fontsize=17, weight='bold'); ax.text(22.7, y + 1.75, urteil, ha='right', va='center', fontsize=16, weight='bold', color=c); ax.text(.3, y + .95, unter, va='center', fontsize=13.5, color='#444')
        for i, a in enumerate(art):
            if a == ' ': continue
            fc, ec, tx, tc = {'a': (GREEN, GREEN, '5 ha', 'white'), 'x': (RED, RED, '✗', 'white'), 'f': ('white', '#9dc089', '', INK), 'z': ('#FBE3E3', RED, '5 ha', RED), '-': ('#f1f3f5', '#e1e5e9', '', INK)}[a]
            ax.add_patch(FancyBboxPatch((.3 + 1.122 * i, y - .75), 1.0, 1.15, boxstyle='round,pad=0,rounding_size=.12', fc=fc, ec=ec, lw=1.8, ls=(0, (3, 2)) if a == 'z' else '-')); ax.text(.8 + 1.122 * i, y - .19, tx, ha='center', va='center', fontsize=12.5, weight='bold', color=tc, family='DejaVu Sans' if a == 'x' else 'sans-serif')
    reihe(6.15, 'Mulchen' if D else 'Mulching', 'Zeitfenster 4 Wochen = 20 Arbeitstage, davon 4 Tage Werkstatt' if D else 'time window 4 weeks = 20 working days, 4 of them in the workshop', 'aaxxxxaaaa' + 'f' * 10, 'einer genügt ✓'.replace(' ✓', '') if D else 'one is enough', '#12734c')
    reihe(2.55, 'Eilige Arbeit, z. B. Hacken' if D else 'Urgent work, e.g. hoeing', 'Zeitfenster 4 Arbeitstage' if D else 'time window 4 working days', 'aaaazz' + ' ' * 2 + '-' * 12, 'einer schafft es nicht' if D else 'one cannot do it', RED)
    ax.plot([.3 + 1.122 * 4 - .06] * 2, [1.55, 3.25], color=INK, lw=3); ax.text(7.35, 1.98 + .38, 'zu spät' if D else 'too late', va='center', fontsize=14, weight='bold', color=RED)
    for x, fc, ec, t in ((.3, GREEN, GREEN, 'Arbeitstag' if D else 'working day'), (5.1, RED, RED, 'Ausfall' if D else 'breakdown'), (9.0, 'white', '#9dc089', 'Reserve' if D else 'reserve')): ax.add_patch(FancyBboxPatch((x, .35), .55, .55, boxstyle='round,pad=0,rounding_size=.1', fc=fc, ec=ec, lw=1.8)); ax.text(x + .8, .61, t, va='center', fontsize=13.5)
    ax.text(22.7, .61, 'Ein Roboter braucht 6 Tage für 30 ha.' if D else 'One robot needs 6 days for 30 ha.', ha='right', va='center', fontsize=13.5, color='#444')


KOSTEN = [('Akku (zwei Stück), Ladegerät', 'Batteries (two), charger', 5, '#B8860B'), ('Antrieb', 'Drive', 4, GREEN), ('Rahmen, Räder, Gehäuse', 'Frame, wheels, housing', 3, GREEN), ('Mulchwerk', 'Mower deck', 3, ORANGE), ('Sensoren', 'Sensors', 3, '#0E7C8B'), ('Rechner', 'Computers', 3, PURPLE), ('Sicherheit', 'Safety', 3, RED), ('Kabel, Kleinteile', 'Cables, small parts', 2, '#7b8791'), ('Montage und Test', 'Assembly and testing', 4, '#5b6874'), ('Entwicklung (100 Stück)', 'Development (100 units)', 5, '#5b6874'), ('Vertrieb, Service', 'Sales, service', 5, '#5b6874')]


@_show
def kostenschaetzung(L='de', figsize=(11.5, 4.5)):
    """Überschlag des Verkaufspreises (Tsd. €, angenommene Werte) als Treppe; Grenze 15,4 aus dem Widget betrieb."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.4); ax.set_aspect('auto'); X = lambda v: 7.0 + v * .387; h = .69; top = 8.15; GR = 15.385
    ax.add_patch(Rectangle((X(0), .55), X(GR) - X(0), 8.0, fc='#E8F5EE', ec='none')); ax.add_patch(Rectangle((X(GR), .55), X(41) - X(GR), 8.0, fc='#FDF1F1', ec='none'))
    s = 0
    for i, (de, en, w, c) in enumerate(KOSTEN):
        y = top - h * i; ax.text(6.75, y, de if D else en, ha='right', va='center', fontsize=13.2)
        ax.add_patch(Rectangle((X(s), y - .27), X(w) - X(0), .54, fc=c, ec='white', lw=1)); ax.text((X(s) + X(s + w)) / 2, y - .01, f'{w}.000' if D else f'{w},000', ha='center', va='center', fontsize=10.8 if w > 2 else 9.4, color='white', weight='bold'); s += w
        if i < len(KOSTEN) - 1: ax.plot([X(s)] * 2, [y - .27, y - h + .27], color='#999', lw=1.2)
    ax.plot([X(GR)] * 2, [.35, 8.72], color='#12734c', lw=3); ax.text(X(GR), 9.13, 'Höchstpreis bei 30 ha: 15.400 €' if D else 'maximum price at 30 ha: €15,400', ha='center', va='center', fontsize=14.5, weight='bold', color='#12734c')
    ax.plot([X(26)] * 2, [top - 7 * h - .3, .95], color='#777', lw=1.4, ls=':'); ax.text(X(26) - .15, 1.15, 'Material: 26.000 €' if D else 'material: €26,000', ha='right', va='center', fontsize=13, color='#444')
    ax.plot([X(40)] * 2, [top - 10 * h - .3, .35], color=RED, lw=3); ax.text(X(40) - .2, .42, 'geschätzter Preis: 40.000 €' if D else 'estimated price: €40,000', ha='right', va='center', fontsize=14.5, weight='bold', color=RED)


@_show
def varianten(L='de', figsize=(11.5, 4.5)):
    """Die Varianten, die das Widget betrieb vergleicht (gleiche Farben, Startpreise und Arbeitsanteile)."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9); GR = '#5b6874'
    ax.text(3.55, 8.68, 'heute' if D else 'today', ha='center', va='center', fontsize=13.5, color='#666'); ax.text(14.85, 8.68, 'drei Wege ohne Fahrer' if D else 'three ways without a driver', ha='center', va='center', fontsize=13.5, color='#666')
    ax.plot([6.45, 6.45], [1.35, 8.9], color='#aab4bd', lw=1.8, ls=(0, (4, 3)))
    V = [('anbau', 'Fahrer' if D else 'Driver', GR, 'Traktor und Mulcher\nsind vorhanden' if D else 'tractor and mulcher\nalready exist', 1, 'alles, mit Fahrer' if D else 'everything, with driver', 'kein Kauf' if D else 'no purchase'),
         ('traktor', 'Autonomer Traktor' if D else 'Autonomous tractor', BLUE, 'vorhandenen Traktor\nnachrüsten' if D else 'retrofit the\nexisting tractor', 1, 'alle Pflegearbeiten' if D else 'all care work', 'Satz: 45.000 €' if D else 'kit: €45,000'),
         ('traeger', 'Geräteträger' if D else 'Carrier', GREEN, 'neue Maschine, übliche\nAnbaugeräte' if D else 'new machine, standard\nimplements', 1, 'alle Pflegearbeiten' if D else 'all care work', 'Maschine: 150.000 €' if D else 'machine: €150,000'),
         ('spezial', 'Spezialroboter' if D else 'Specialised robot', PURPLE, 'neuer kleiner Roboter,\neigenes Mulchwerk' if D else 'new small robot,\nown mower deck', .25, 'nur Mulchen (ein Viertel)' if D else 'only mulching (a quarter)', 'Roboter: 40.000 €' if D else 'robot: €40,000')]
    for i, (art, name, c, was, teil, arbeit, preis) in enumerate(V):
        x = [3.35, 9.45, 14.85, 20.25][i]; w = 5.15
        ax.add_patch(FancyBboxPatch((x - w / 2, 1.4), w, 6.9, boxstyle='round,pad=0,rounding_size=.2', fc='#F7F9FB', ec=c, lw=2.5))
        ax.text(x, 7.8, name, ha='center', va='center', fontsize=15.5, weight='bold', color=c)
        feldrobotik(ax, art, x, 5.35, .85, '#d9dee3' if i == 0 else c)
        if i == 0: ax.patches[-1].remove()   # herkömmliches Gerät ohne Sensor
        ax.text(x, 4.55, was, ha='center', va='center', fontsize=12.5, color='#333', linespacing=1.12)
        ax.add_patch(Rectangle((x - 2.2, 3.15), 4.4, .42, fc='white', ec=c, lw=1.3)); ax.add_patch(Rectangle((x - 2.2, 3.15), 4.4 * teil, .42, fc=c, ec='none')); ax.text(x, 2.75, arbeit, ha='center', va='center', fontsize=12.2, color='#444')
        ax.text(x, 1.92, preis, ha='center', va='center', fontsize=14, weight='bold', color=c)
    ax.text(11.5, .72, 'Nicht im Vergleich: das robotische Anbaugerät, denn dort bleibt der Fahrer.' if D else 'Not compared: the robotic implement, because the driver stays.', ha='center', va='center', fontsize=13, color='#555')
