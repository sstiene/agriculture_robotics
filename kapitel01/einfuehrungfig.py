# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 1. Grundlage: agrarfig.py. DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _de, _leer, _rad, _baum


@_show
def treiber(L='de', figsize=(11.5, 4.1)):
    """Vier Treiber, je eine belegte Zahl (Quellen auf der Folie)."""
    fig, axs = plt.subplots(1, 4, figsize=figsize)
    fig.subplots_adjust(left=.02, right=.98, bottom=.12, top=.70, wspace=.22)
    dat = [
        (_de(L, 'Arbeitskraft', 'Labour'), _de(L, 'Beschäftigte in der\nLandwirtschaft (DE)', 'People working in\nagriculture (DE)'),
         [938, 876], ['2020', '2023'], _de(L, ['938 000', '876 000'], ['938,000', '876,000']), BLUE),
        (_de(L, 'Bodenschutz', 'Soil protection'), _de(L, 'Mähdrescher,\nvoll beladen', 'Combine harvester,\nfully laden'),
         [4, 36], _de(L, ['um 1958', '2020'], ['c. 1958', '2020']), ['4 t', '36 t'], ORANGE),
        (_de(L, 'Präzision', 'Precision'), _de(L, 'Herbizid im Feldversuch\n(Zuckerrohr)', 'Herbicide in a field trial\n(sugarcane)'),
         [100, 65], _de(L, ['Fläche', 'Spot'], ['Broadcast', 'Spot']), _de(L, ['100 %', '65 %'], ['100%', '65%']), GREEN),
    ]
    for ax, (t, u, v, x, lab, c) in zip(axs, dat):
        ax.bar([0, 1], v, width=.62, color=['#C5CDD5', c])
        for i in (0, 1):
            ax.text(i, v[i] + max(v) * .03, lab[i], ha='center', va='bottom', fontsize=15, weight='bold', color=INK)
        ax.set_xticks([0, 1], x, fontsize=13); ax.set_yticks([]); ax.spines['left'].set_visible(False)
        ax.set_xlim(-.6, 1.6); ax.set_ylim(0, max(v) * 1.15); ax.tick_params(length=0)
        ax.text(.5, 1.36, t, transform=ax.transAxes, ha='center', va='center', fontsize=17, weight='bold', color=c)
        ax.text(.5, 1.16, u, transform=ax.transAxes, ha='center', va='center', fontsize=12.5, color='#555')
    ax = axs[3]; ax.axis('off'); ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.text(.5, 1.36, _de(L, 'Nachweise', 'Record keeping'), transform=ax.transAxes, ha='center', va='center', fontsize=17, weight='bold', color=PURPLE)
    ax.text(.5, 1.16, _de(L, 'Pflanzenschutz elektronisch\naufzeichnen (DE)', 'Electronic crop protection\nrecords (DE)'), transform=ax.transAxes, ha='center', va='center', fontsize=12.5, color='#555')
    ax.add_patch(FancyBboxPatch((.16, .12), .68, .72, boxstyle='round,pad=0,rounding_size=.05', fc='white', ec=PURPLE, lw=2.5))
    ax.add_patch(Rectangle((.16, .64), .68, .2, fc=PURPLE))
    ax.text(.5, .735, _de(L, 'Januar', 'January'), ha='center', va='center', color='white', fontsize=15, weight='bold')
    ax.text(.5, .45, '1', ha='center', va='center', fontsize=44, weight='bold', color=INK)
    ax.text(.5, .21, '2027', ha='center', va='center', fontsize=16, color='#555')
    ax.text(.5, -.075, _de(L, 'Pflicht ab', 'mandatory from'), ha='center', va='center', fontsize=13)


# ---------- Piktogramme (Mittelpunkt x, y; Maßstab s) ----------
def pikto(ax, art, x, y, s=1., c=BLUE):
    P = lambda *p, **k: ax.add_patch(Polygon([(x + a * s, y + b * s) for a, b in p], closed=True, fc=k.get('fc', c), ec=k.get('ec', 'none'), lw=1.5))
    Z = lambda *p, lw=2.5, col=INK: ax.plot([x + a * s for a, _ in p], [y + b * s for _, b in p], color=col, lw=lw, solid_capstyle='round')
    if art == 'feld':                 # leichter Roboter mit Solardach
        Z((-.42, .12), (-.42, .34)); Z((.42, .12), (.42, .34))
        P((-.6, .34), (.6, .34), (.55, .44), (-.55, .44), fc='#27496d'); P((-.5, .02), (.5, .02), (.5, .16), (-.5, .16))
        Z((-.15, .02), (-.15, -.2)); Z((.15, .02), (.15, -.2)); _rad(ax, x - .42 * s, y - .1 * s, .13 * s); _rad(ax, x + .42 * s, y - .1 * s, .13 * s)
    if art == 'traktor':              # fahrerloser Traktor, ohne Kabine
        P((-.55, .0), (.6, .0), (.6, .28), (-.1, .32), (-.2, .4), (-.55, .4)); Z((-.35, .4), (-.35, .56)); ax.add_patch(Circle((x - .35 * s, y + .58 * s), .05 * s, fc=ORANGE))
        _rad(ax, x - .32 * s, y - .02 * s, .24 * s); _rad(ax, x + .42 * s, y - .1 * s, .15 * s)
    if art == 'ernte':                # Greifarm vor Frucht
        P((-.6, -.12), (-.05, -.12), (-.05, .06), (-.6, .06)); _rad(ax, x - .48 * s, y - .17 * s, .09 * s); _rad(ax, x - .17 * s, y - .17 * s, .09 * s)
        Z((-.32, .06), (-.2, .42), (.2, .3), lw=4, col=c); Z((.2, .3), (.3, .38)); Z((.2, .3), (.3, .22))
        ax.add_patch(Circle((x + .42 * s, y + .3 * s), .12 * s, fc=RED)); Z((.42, .42), (.46, .52), lw=2, col=GREEN)
    if art == 'stall':                # Kuh in der Melkbox
        Z((-.62, -.25), (-.62, .55), (.62, .55), (.62, -.25), lw=3, col=c)
        ax.add_patch(Ellipse((x, y + .16 * s), .74 * s, .36 * s, fc='#f7f7f7', ec=INK, lw=1.5)); ax.add_patch(Ellipse((x - .1 * s, y + .2 * s), .24 * s, .16 * s, fc=INK))
        ax.add_patch(Ellipse((x + .43 * s, y + .28 * s), .22 * s, .17 * s, fc='#f7f7f7', ec=INK, lw=1.5))
        for a in (-.26, -.16, .16, .26): Z((a, .02), (a, -.23), lw=2)
    if art == 'drohne':
        P((-.17, .1), (.17, .1), (.17, .26), (-.17, .26))
        for a in (-1, 1):
            Z((a * .15, .2), (a * .48, .32), lw=3); ax.add_patch(Ellipse((x + a * .48 * s, y + .37 * s), .44 * s, .07 * s, fc='#9fb3c8'))
        P((-.05, .08), (.05, .08), (.2, -.2), (-.2, -.2), fc='#BFE9FA')


@_show
def systemklassen(L='de', figsize=(11.5, 4.5)):
    """Matrix Systemklasse x Einsatzort (typische Zuordnung, eigene Darstellung)."""
    fig, ax = _leer(figsize, 23, 9)
    sp = _de(L, ['Acker', 'Obst und Wein', 'Gewächshaus', 'Stall'], ['Arable field', 'Orchard, vineyard', 'Greenhouse', 'Barn'])
    ze = _de(L, [('feld', 'Spezialroboter fürs Feld', 'säen, hacken, punktuell spritzen'), ('traktor', 'Autonomer Traktor, Geräteträger', 'übliche Geräte ziehen und tragen'),
                 ('ernte', 'Ernteroboter', 'einzelne Früchte greifen'), ('stall', 'Stallroboter', 'melken, füttern, entmisten'), ('drohne', 'Drohne', 'beobachten, ausbringen')],
             [('feld', 'Specialised field robot', 'sow, hoe, spot-spray'), ('traktor', 'Autonomous tractor, carrier', 'pull and carry standard implements'),
              ('ernte', 'Harvesting robot', 'pick individual fruit'), ('stall', 'Barn robot', 'milk, feed, clean'), ('drohne', 'Drone', 'observe, apply')])
    M = [[1, 1, 0, 0], [1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 1], [1, 1, 0, 0]]; col = [GREEN, BLUE, ORANGE, PURPLE, '#0090C8']
    for j, t in enumerate(sp): ax.text(12.1 + 3 * j, 8.55, t, ha='center', va='center', fontsize=14, weight='bold')
    for i, (a, t, u) in enumerate(ze):
        y = 7.2 - 1.62 * i
        ax.add_patch(Rectangle((.2, y - .74), 22.6, 1.48, fc='#F5F7F9' if i % 2 == 0 else 'white'))
        pikto(ax, a, 1.45, y - .1, 1.25, col[i])
        ax.text(2.8, y + .24, t, va='center', fontsize=15.5, weight='bold'); ax.text(2.8, y - .33, u, va='center', fontsize=12.5, color='#555')
        for j in range(4):
            if M[i][j]: pikto(ax, a, 12.1 + 3 * j, y - .1, 1.05, col[i])
            else: ax.plot(12.1 + 3 * j, y, 'o', ms=4, color='#cfd6dc')


@_show
def robotti(L='de', figsize=(11.5, 1.75)):
    fig, ax = _leer(figsize, 23, 3.5)
    st = _de(L, [('2015–2025', 'Entwicklung und Verkauf', 'über 65 Roboter ausgeliefert', GREEN), ('Februar 2026', 'Hersteller insolvent', 'die Liquidität reicht nicht', RED), ('Dezember 2026', 'Neuer Eigentümer', 'britischer Vertriebspartner', BLUE)],
             [('2015–2025', 'Development and sales', 'more than 65 robots delivered', GREEN), ('February 2026', 'Manufacturer bankrupt', 'it runs out of cash', RED), ('December 2026', 'New owner', 'British sales partner', BLUE)])
    ax.plot([1, 22], [2.2, 2.2], color='#b8c2cb', lw=4, zorder=0)
    for i, (d, t, u, c) in enumerate(st):
        x = 4 + 7.5 * i
        ax.add_patch(Circle((x, 2.2), .3, fc=c, ec='white', lw=2)); ax.text(x, 3.05, d, ha='center', va='center', fontsize=14, color=c, weight='bold')
        ax.text(x, 1.25, t, ha='center', va='center', fontsize=15, weight='bold'); ax.text(x, .5, u, ha='center', va='center', fontsize=13, color='#555')


@_show
def stufen(L='de', figsize=(11.5, 4.4)):
    """Autonomiestufen nach AEM (2025), vereinfacht."""
    fig, ax = _leer(figsize, 23, 8.8)
    N = _de(L, ['Manuell', 'Assistiert', 'Teil-\nautomatisiert', 'Bedingt\nautomatisiert', 'Autonom,\nbeaufsichtigt', 'Autonom, ohne\nAufsicht'],
            ['Manual', 'Assisted', 'Partial\nautomation', 'Conditional\nautomation', 'Supervised\nautonomy', 'Unsupervised\nautonomy'])
    R = _de(L, ['macht alles', 'macht das\nmeiste', 'macht wenig,\nüberwacht alles', 'überwacht\naktiv', 'greift bei\nBedarf ein', 'ist nicht\nbeteiligt'],
            ['does\neverything', 'does most\nof it', 'does little,\nmonitors all', 'actively\nsupervises', 'steps in\nwhen needed', 'is not\ninvolved'])
    C = ['#B9C4CE', '#9DB8E8', '#6F9BE3', BLUE, GREEN, '#12734c']; w = 3.55
    for i in range(6):
        x, h = .85 + i * w, 1.5 + .82 * i
        ax.add_patch(Rectangle((x, .15), w - .1, h, fc=C[i]))
        ax.text(x + w / 2 - .05, .15 + h / 2, N[i], ha='center', va='center', color='white' if i > 1 else INK, fontsize=14, weight='bold', linespacing=1.05)
        ax.text(x + w / 2 - .05, h + .55, str(i), ha='center', va='center', fontsize=19, weight='bold', color=C[i] if i > 2 else '#5b7086')
        ax.text(x + w / 2 - .05, h + 1.45, R[i], ha='center', va='center', fontsize=13, color=INK, linespacing=1.05)
    ax.text(.85, 8.2, _de(L, 'Der Mensch …', 'The human …'), fontsize=15, weight='bold', va='center')
    ax.plot([.85 + 3 * w - .05] * 2, [.0, 7.9], color=RED, lw=1.8, ls='--')
    ax.text(.85 + 3 * w - .3, 7.55, _de(L, 'ab hier auch\nvon außen', 'from here also\noff-board'), color=RED, fontsize=13, ha='right', va='center')


@_show
def mulcher(L='de', figsize=(11.5, 4.7)):
    """Schematische Seitenansicht des Mulchers mit den Phasen des Kreislaufs."""
    fig, ax = _leer(figsize, 23, 9.4)
    for x in (1.4, 21.4): _baum(ax, x, 1.3, 1.)
    ax.add_patch(Rectangle((0, .9), 23, .4, fc='#B79A78'))
    rng = np.random.default_rng(2)
    for x in np.arange(.1, 22.9, .13):                 # rechts hoch, links gemulcht
        h = .85 + .35 * rng.random() if x > 9.4 else .2 + .08 * rng.random()
        ax.plot([x, x + .1 * (rng.random() - .5)], [1.3, 1.3 + h], color='#4E9A4B' if x > 9.4 else '#A9C99A', lw=2)
    ax.add_patch(FancyBboxPatch((9.6, 2.5), 5.2, 1.35, boxstyle='round,pad=0,rounding_size=.25', fc='#DCE6F5', ec=BLUE, lw=2.5))
    ax.text(12.2, 3.17, _de(L, 'Akku und Rechner', 'Battery, computer'), ha='center', va='center', fontsize=13.5)
    _rad(ax, 10.7, 2.05, .78); _rad(ax, 13.8, 2.05, .78)
    ax.add_patch(Polygon([(7.1, 1.65), (9.3, 1.65), (9.3, 2.75), (7.5, 2.75)], fc='#F6D3B3', ec=ORANGE, lw=2.5)); ax.plot([9.3, 9.8], [2.5, 2.9], color=INK, lw=5)
    ax.plot([10.4, 10.4], [3.85, 5.0], color=INK, lw=3); ax.add_patch(Ellipse((10.4, 5.05), 1., .4, fc=INK))
    ax.add_patch(Rectangle((14.0, 3.85), .65, .5, fc=INK)); ax.add_patch(Polygon([(14.65, 4.1), (19.2, 5.3), (19.2, 2.3)], fc=GREEN, alpha=.18))
    ax.add_patch(Rectangle((7.25, 2.75), .5, .42, fc=INK)); ax.add_patch(Polygon([(7.4, 2.8), (4.6, 1.4), (7.0, 1.4)], fc=PURPLE, alpha=.25))
    ax.annotate('', (19.0, .4), (15.4, .4), arrowprops=dict(arrowstyle='-|>', lw=2.5, color='#444')); ax.text(15.1, .4, _de(L, 'Fahrtrichtung', 'direction of travel'), ha='right', va='center', fontsize=13)
    B = _de(L, [(11.6, 8.75, 'Planen', 'Reihen und Reihenfolge', 0, None), (13.6, 6.3, 'Fahren', 'GNSS und LiDAR', 1, (10.85, 5.2)), (9.0, 6.3, 'Arbeiten', 'Drehzahl, Höhe', 2, (8.6, 2.85)),
                (4.9, 7.5, 'Ergebnis erfassen', 'Kamera auf Mulchbild', 3, (7.45, 3.25)), (18.4, 7.6, 'Anpassen', 'z. B. langsamer fahren', 4, None)],
            [(11.6, 8.75, 'Plan', 'rows and their order', 0, None), (13.6, 6.3, 'Drive', 'GNSS and lidar', 1, (10.85, 5.2)), (9.0, 6.3, 'Work', 'speed, height', 2, (8.6, 2.85)),
             (4.9, 7.5, 'Assess result', 'camera on the mown strip', 3, (7.45, 3.25)), (18.4, 7.6, 'Adapt', 'e.g. drive more slowly', 4, None)])
    for x, y, t, u, i, z in B:
        if z: ax.annotate('', z, (x + (.5 if x < 8 else -.2 if x < 10 else -1.2), y - .62), arrowprops=dict(arrowstyle='-', lw=1.8, color=PHASE[i]))
        ax.text(x, y + .28, t, ha='center', va='center', fontsize=15.5, weight='bold', color=PHASE[i], bbox=dict(fc='white', ec='none', pad=1.5))
        ax.text(x, y - .32, u, ha='center', va='center', fontsize=12.5, color='#333', bbox=dict(fc='white', ec='none', pad=1.2))


@_show
def aufbau(L='de', figsize=(11.5, 4.3)):
    """Kapitel (oben) und Praktikum (unten)."""
    fig, ax = _leer(figsize, 23, 8.6)
    K = _de(L, ['Ein-\nführung', 'Maschine', 'Sensorik', 'Lokali-\nsierung', 'Navi-\ngation', 'Smart Im-\nplements', 'KI und\nBilder', 'Qualität\nregeln', 'Stö-\nrungen', 'Sicherheit,\nRecht', 'Daten,\nKosten'],
            ['Intro-\nduction', 'Machine', 'Sensors', 'Locali-\nsation', 'Navi-\ngation', 'Smart im-\nplements', 'AI and\nvision', 'Quality\ncontrol', 'Faults', 'Safety,\nlaw', 'Data,\ncosts'])
    F = ['#5b6874', GREEN, GREEN, GREEN, GREEN, ORANGE, ORANGE, PURPLE, RED, '#5b6874', '#5b6874']
    P = _de(L, [(1, [2], 'ROS 2\nkennenlernen'), (2, [3], 'Sensoren\naufzeichnen'), (3, [4], 'Wo bin ich?'), (4, [5], 'Navigation\nmit Nav2'), (5, [6, 7], 'Sehen und\nhandeln'), (6, [8], 'Qualität\nmessen')],
            [(1, [2], 'Getting to\nknow ROS 2'), (2, [3], 'Recording\nsensor data'), (3, [4], 'Where am I?'), (4, [5], 'Navigation\nwith Nav2'), (5, [6, 7], 'Seeing and\nacting'), (6, [8], 'Measuring\nquality')])
    w = 2.05; X = lambda k: .25 + (k - 1) * w
    ax.text(.25, 8.1, _de(L, 'Vorlesung: die Konzepte', 'Lecture: the concepts'), fontsize=16, weight='bold', va='center')
    for k in range(1, 12):
        ax.add_patch(FancyBboxPatch((X(k) + .05, 5.0), w - .13, 2.35, boxstyle='round,pad=0,rounding_size=.15', fc=F[k - 1], ec='none'))
        ax.text(X(k) + w / 2, 6.8, str(k), ha='center', va='center', color='white', fontsize=18, weight='bold')
        ax.text(X(k) + w / 2, 5.75, K[k - 1], ha='center', va='center', color='white', fontsize=11.5, linespacing=1.05)
    for n, ks, t in P:
        x0, x1 = X(ks[0]), X(ks[-1]) + w; m = (x0 + x1) / 2
        ax.annotate('', (m, 3.05), (m, 4.95), arrowprops=dict(arrowstyle='-|>', lw=2, color=GREY))
        ax.add_patch(FancyBboxPatch((x0 + .05, .95), x1 - x0 - .13, 2.05, boxstyle='round,pad=0,rounding_size=.15', fc='#EAF8FE', ec='#0090C8', lw=2))
        ax.text(m, 2.5, str(n), ha='center', va='center', fontsize=16, weight='bold', color='#0079A8'); ax.text(m, 1.65, t, ha='center', va='center', fontsize=10.8, linespacing=1.05)
    ax.text(.25, .4, _de(L, 'Praktikum: ROS 2 am echten Roboter', 'Lab course: ROS 2 on the real robot'), fontsize=16, weight='bold', va='center', color='#0079A8')


@_show
def klassen(L='de', figsize=(11.5, 4.6)):
    """Vier Klassen der Feldrobotik: farbig = der Roboter, grau = herkömmliche Technik."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2)
    N = [('traktor', 'Autonomer Traktor' if D else 'Autonomous tractor', 'ab Werk oder nachgerüstet' if D else 'factory-built or retrofitted', 'autonom' if D else 'autonomous', 'vorhanden' if D else 'existing', 'John Deere 9RX\nPTx Trimble OutRun', BLUE),
         ('traeger', 'Autonomer Geräteträger' if D else 'Autonomous carrier', 'ohne Kabine' if D else 'no cab', 'autonom' if D else 'autonomous', 'vorhanden' if D else 'existing', 'AgXeed AgBot\nKrone/Lemken VTE', GREEN),
         ('spezial', 'Spezialroboter' if D else 'Specialised robot', 'Fahrzeug und Werkzeug in einem' if D else 'vehicle and tool in one', 'autonom' if D else 'autonomous', 'eigenes' if D else 'its own', 'FarmDroid FD20\nLero (Nature Robots)', PURPLE),
         ('anbau', 'Robotisches Anbaugerät' if D else 'Robotic implement', 'am normalen Traktor' if D else 'on a normal tractor', 'mit Fahrer' if D else 'with a driver', 'ist der Roboter' if D else 'is the robot', 'Carbon Robotics LaserWeeder\nEcorobotix ARA', ORANGE)]
    for i, (a, t, u, f, g, b, c) in enumerate(N):
        x = 2.95 + 5.7 * i; k = c if c != ORANGE else '#C2640F'
        ax.add_patch(FancyBboxPatch((x - 2.7, .2), 5.4, 8.8, boxstyle='round,pad=0,rounding_size=.2', fc='#FAFBFC', ec=c, lw=2.5)); ax.text(x, 8.5, t, ha='center', va='center', fontsize=14.5, weight='bold', color=k); ax.text(x, 7.85, u, ha='center', va='center', fontsize=12, color='#555')
        feldrobotik(ax, a, x, 4.9, 1.0, c)
        ax.text(x - 2.4, 4.1, 'Fahren' if D else 'Driving', va='center', fontsize=13, color='#666'); ax.text(x + 2.4, 4.1, f, va='center', ha='right', fontsize=13, weight='bold', color=k if i < 3 else '#666'); ax.text(x - 2.4, 3.35, 'Gerät' if D else 'Tool', va='center', fontsize=13, color='#666'); ax.text(x + 2.4, 3.35, g, va='center', ha='right', fontsize=13, weight='bold', color=k if i > 1 else '#666')
        ax.plot([x - 2.4, x + 2.4], [2.8, 2.8], color='#dde2e6', lw=1.2); ax.text(x, 2.35, 'zum Beispiel' if D else 'for example', ha='center', va='center', fontsize=11.5, color='#777'); ax.text(x, 1.25, b, ha='center', va='center', fontsize=12.2, linespacing=1.35)
