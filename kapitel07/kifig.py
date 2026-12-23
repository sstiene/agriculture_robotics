# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 7. Grundlage: agrarfig.py. Alle Bilder sind gezeichnet. DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _de, _leer

KULTUR, KRAUT = '#2e8b57', '#C9622B'


def ruebe(ax, x, y, s=1., c=KULTUR, w=0., z=3):
    for a in (20, 100, 160, 235, 305): t = np.radians(a + w); ax.add_patch(Ellipse((x + .52 * s * np.cos(t), y + .52 * s * np.sin(t)), 1.0 * s, .46 * s, angle=a + w, fc=c, ec='#1d5f3a' if c == KULTUR else 'none', lw=.8, zorder=z))


def kraut(ax, x, y, s=1., c=KRAUT, w=0., z=3):
    for a in range(0, 360, 45): t = np.radians(a + w); ax.plot([x, x + .75 * s * np.cos(t)], [y, y + .75 * s * np.sin(t)], color=c, lw=3.4 * s, solid_capstyle='round', zorder=z)


@_show
def aufgaben(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9); B = '#D9C7AE'
    N = [('Kultur oder Unkraut?' if D else 'Crop or weed?', 'hacken, spritzen' if D else 'hoe, spray', GREEN), ('Reif oder unreif?' if D else 'Ripe or unripe?', 'ernten' if D else 'harvest', ORANGE), ('Gesund oder krank?' if D else 'Healthy or diseased?', 'behandeln, melden' if D else 'treat, report', PURPLE), ('Mensch oder Pfahl?' if D else 'Person or post?', 'anhalten' if D else 'stop', RED)]
    for i, (t, u, c) in enumerate(N):
        x = .35 + 5.7 * i; ax.add_patch(Rectangle((x, 2.0), 5.2, 5.3, fc=[B, '#E9F2FB', '#F3F5EC', '#E9F2FB'][i], ec=c, lw=3)); ax.text(x + 2.6, 8.15, t, ha='center', va='center', fontsize=16.5, weight='bold', color=c); ax.text(x + 2.6, 1.05, u, ha='center', va='center', fontsize=15)
        if i == 0: ruebe(ax, x + 1.5, 5.8, .95); ruebe(ax, x + 3.7, 3.5, .95, w=30); kraut(ax, x + 3.9, 5.9, .9, '#4c8a3a'); kraut(ax, x + 1.4, 3.4, .75, '#4c8a3a', 20)
        if i == 1:
            ax.plot([x, x + 5.2], [6.6, 6.2], color='#8A6A4A', lw=6)
            for a, b, f in ((1.1, 4.9, RED), (2.7, 4.2, '#8fbf3f'), (4.2, 4.8, '#D8A02A'), (1.9, 3.0, RED)): ax.plot([x + a, x + a], [b + .5, 6.4], color='#6b8f3a', lw=2); ax.add_patch(Circle((x + a, b), .62, fc=f, ec='#5a3d2a', lw=1)); ax.add_patch(Ellipse((x + a - .2, b + .22), .25, .15, fc='white', alpha=.6))
        if i == 2:
            for a, k in ((1.45, 0), (3.75, 1)):
                ax.add_patch(Ellipse((x + a, 4.7), 1.75, 4.2, fc='#4E9A4B' if not k else '#9BAA4A', ec='#2d6b2b')); ax.plot([x + a, x + a], [2.6, 6.7], color='#e2ecd0', lw=2)
                if k: [ax.add_patch(Circle((x + a + p, 4.7 + q), r, fc='#6b3f1d', ec='#D8A02A', lw=2)) for p, q, r in ((-.4, .9, .2), (.35, .2, .26), (-.3, -.8, .17), (.3, -1.2, .13), (.25, 1.3, .14))]
        if i == 3:
            ax.add_patch(Rectangle((x + .07, 2.05), 5.06, 1.1, fc='#C6E0B4')); ax.add_patch(Rectangle((x + 1.2, 2.7), .35, 3.2, fc='#8A6A4A')); X = x + 3.6; ax.add_patch(Circle((X, 5.75), .36, fc='#e0b08a')); ax.add_patch(FancyBboxPatch((X - .42, 4.05), .84, 1.25, boxstyle='round,pad=0,rounding_size=.2', fc='#2F6FDF')); [ax.add_patch(Rectangle((X + d, 2.8), .32, 1.3, fc='#333')) for d in (-.38, .06)]


def _feld(ax, x, y, farbe=True):
    ax.add_patch(Rectangle((x, y), 6.8, 4.9, fc='#D9C7AE', ec='#a58f70', lw=1)); K = [(1.3, 3.6), (3.4, 3.7), (5.5, 3.55), (1.35, 1.3), (5.45, 1.25)]; U = [(2.4, 2.5, .75), (4.6, 2.45, .6), (3.35, 1.05, .8)]
    for a, b in K: ruebe(ax, x + a, y + b, .78, w=a * 40)
    for a, b, s in U: kraut(ax, x + a, y + b, s, '#4c8a3a')
    return K, U


@_show
def methoden(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    N = [('Klassifikation' if D else 'Classification', 'Was ist im Bild?' if D else 'What is in the image?', 'Feld auswählen' if D else 'select the field', BLUE), ('Detektion' if D else 'Detection', 'Wo ist es?' if D else 'Where is it?', 'Düse öffnen, Messer führen' if D else 'open a nozzle, guide a blade', ORANGE), ('Segmentierung' if D else 'Segmentation', 'Welche Pixel gehören dazu?' if D else 'Which pixels belong to it?', 'Blattfläche messen, Laser zielen' if D else 'measure leaf area, aim a laser', PURPLE)]
    for i, (t, u, v, c) in enumerate(N):
        x = .5 + 7.6 * i; ax.text(x + 3.4, 8.5, t, ha='center', va='center', fontsize=18, weight='bold', color=c); ax.text(x + 3.4, 7.75, u, ha='center', va='center', fontsize=14); K, U = _feld(ax, x, 2.2)
        if i == 0: ax.add_patch(FancyBboxPatch((x + 1.3, 4.1), 4.2, 1.1, boxstyle='round,pad=0,rounding_size=.15', fc=c, zorder=8)); ax.text(x + 3.4, 4.65, 'Unkraut: ja, 94 %' if D else 'weeds: yes, 94%', ha='center', va='center', color='white', fontsize=15.5, weight='bold', zorder=9)
        if i == 1:
            for a, b in K: ax.add_patch(Rectangle((x + a - .82, 2.2 + b - .82), 1.64, 1.64, fc='none', ec='#12734c', lw=2.5, zorder=8))
            for a, b, s in U: ax.add_patch(Rectangle((x + a - .72, 2.2 + b - .72), 1.44, 1.44, fc='none', ec=RED, lw=3, zorder=8))
        if i == 2:
            ax.add_patch(Rectangle((x, 2.2), 6.8, 4.9, fc='#4a4038', zorder=4))
            for a, b in K: ruebe(ax, x + a, 2.2 + b, .78, '#38D27C', a * 40, 6)
            for a, b, s in U: kraut(ax, x + a, 2.2 + b, s, '#FF5A4D', 0, 6)
        ax.text(x + 3.4, 1.4, 'reicht für:' if D else 'enough to:', ha='center', va='center', fontsize=12.5, color='#666'); ax.text(x + 3.4, .7, v, ha='center', va='center', fontsize=14.5, weight='bold')


@_show
def pipeline(L='de', figsize=(11.5, 4.1)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.2)
    N = [('Vortrainiert' if D else 'Pretrained', 'Millionen Alltagsbilder,\nkennt Kanten und Formen' if D else 'millions of everyday images,\nknows edges and shapes', '#5b6874'), ('Eigene Bilder' if D else 'Own images', 'einige Hundert bis\nTausend, beschriftet' if D else 'a few hundred to\na thousand, labelled', ORANGE), ('Feinjustieren' if D else 'Fine-tune', 'letzte Anpassung an\nKultur und Unkraut' if D else 'final adaptation to\ncrops and weeds', PURPLE), ('Prüfen' if D else 'Test', 'auf Feldern, die das\nModell nie gesehen hat' if D else 'on fields the model\nhas never seen', RED), ('Aufs Gerät' if D else 'Deploy', 'verkleinern, exportieren,\nTempo messen' if D else 'shrink, export,\nmeasure speed', GREEN)]
    for i, (t, u, c) in enumerate(N):
        x = 2.35 + 4.58 * i; ax.add_patch(Circle((x, 6.5), .85, fc=c)); ax.text(x, 6.5, str(i + 1), ha='center', va='center', color='white', fontsize=22, weight='bold'); ax.text(x, 4.8, t, ha='center', va='center', fontsize=17, weight='bold', color=c); ax.text(x, 3.4, u, ha='center', va='center', fontsize=12.6, color='#333', linespacing=1.25)
        if i < 4: pfeil(ax, (x + 1.1, 6.5), (x + 3.45, 6.5), '#999', 3)
    ax.plot([16.1, 16.1, 6.95], [2.2, 1.3, 1.3], color=RED, lw=2.5); pfeil(ax, (6.95, 1.3), (6.95, 2.4), RED, 2.5); ax.text(11.5, .75, 'Fehler gefunden? Genau solche Bilder nachliefern.' if D else 'Found errors? Collect more of exactly those images.', ha='center', va='center', fontsize=14.5, color=RED)


@_show
def saison(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9); G = [.35, .6, .95, 1.35]
    S = ['Keimblatt' if D else 'Seedling', '4-Blatt' if D else '4 leaves', '8-Blatt' if D else '8 leaves', 'Reihenschluss' if D else 'Closed rows']; Z = [('Mittagssonne' if D else 'Midday sun', '#E8D8BD', 0), ('Bewölkt, nass' if D else 'Overcast, wet', '#8F7C66', 0), ('Tiefe Sonne' if D else 'Low sun', '#E3B77E', 1)]
    for i, s in enumerate(S): ax.text(6.4 + 4.75 * i, 8.5, s, ha='center', va='center', fontsize=16, weight='bold', color='#2d6b2b')
    for j, (z, b, sch) in enumerate(Z):
        y = 5.85 - 2.55 * j; ax.text(3.7, y + 1.05, z, ha='right', va='center', fontsize=15, weight='bold')
        for i, g in enumerate(G):
            x = 4.15 + 4.75 * i; r = Rectangle((x, y), 4.5, 2.1, fc=b, ec='white', lw=2); ax.add_patch(r); n0 = len(ax.patches)
            for a in (.85, 2.25, 3.65):
                if sch: ax.add_patch(Ellipse((x + a + .75 * g, y + 1.0), 1.7 * g, .75 * g, fc='#5a4126', alpha=.55, zorder=2))
                ruebe(ax, x + a, y + 1.08, g * .82, ['#3d9b5f', '#2f6b46', '#6b9b3a'][j], 31 * a)
            [p.set_clip_path(r) for p in ax.patches[n0:]]
    pfeil(ax, (4.2, .35), (23 - .2, .35), INK, 2.2); ax.text(3.7, .35, 'Saison' if D else 'Season', ha='right', va='center', fontsize=14.5)


@_show
def transfer(L='de', figsize=(11.5, 3.9)):
    """Ergebnis aus chalmers2026: mAP50-95 im Quell- und im Zieldatensatz."""
    D = L == 'de'; fig, a = plt.subplots(figsize=figsize); fig.subplots_adjust(left=.30, right=.97, top=.97, bottom=.17)
    a.barh([1, 0], [.669, .409], color=[GREEN, RED], height=.58); a.set_yticks([1, 0], ['Bekannte Daten\n(gleicher Datensatz)' if D else 'Known data\n(same dataset)', 'Fremde Daten\n(anderer Datensatz)' if D else 'Unknown data\n(different dataset)'], fontsize=16)
    for y, v in ((1, .669), (0, .409)): a.text(v + .012, y, f'{v:.2f}'.replace('.', ',' if D else '.'), va='center', fontsize=24, weight='bold', color=GREEN if y else RED)
    a.annotate('', (.409, .42), (.669, .42), arrowprops=dict(arrowstyle='-|>', lw=3, color=INK)); a.text(.54, .30, '39 % weniger' if D else '39% less', ha='center', va='center', fontsize=17, weight='bold')
    a.set_xticks(np.arange(0, .81, .2), [f'{v:.1f}'.replace('.', ',' if D else '.') for v in np.arange(0, .81, .2)]); a.set_xlim(0, .85); a.set_xlabel('Trefferqualität mAP (1 = perfekt)' if D else 'detection quality mAP (1 = perfect)', fontsize=14); a.tick_params(axis='x', labelsize=12); a.tick_params(axis='y', length=0)


@_show
def rechenleistung(L='de', figsize=(11.5, 4.4)):
    D = L == 'de'; fig, a = plt.subplots(figsize=figsize); fig.subplots_adjust(left=.09, right=.97, top=.96, bottom=.16)
    N = [('winzig' if D else 'tiny', 95, 62, 5), ('klein' if D else 'small', 60, 71, 14), ('mittel' if D else 'medium', 31, 77, 40), ('groß' if D else 'large', 15, 80, 95), ('sehr groß' if D else 'very large', 6, 81.5, 190)]
    a.axvspan(0, 25, color=RED, alpha=.09); a.axvspan(25, 110, color=GREEN, alpha=.08); a.text(12.5, 57.3, 'zu langsam' if D else 'too slow', ha='center', color=RED, fontsize=15, weight='bold'); a.text(75, 85, 'schnell genug für 8 km/h' if D else 'fast enough for 8 km/h', ha='center', color='#12734c', fontsize=15, weight='bold')
    a.plot([n[1] for n in N], [n[2] for n in N], color='#9fb3c8', lw=2.5, zorder=1)
    for t, f, g, m in N: a.scatter(f, g, s=60 + m * 16, color=BLUE, alpha=.75, zorder=3); a.annotate(t, (f, g), xytext=(0, -16 - m ** .5 * 2.1), textcoords='offset points', ha='center', va='top', fontsize=14.5, weight='bold')
    a.set(xlim=(0, 110), ylim=(55, 88)); a.set_xlabel('Bilder pro Sekunde auf dem Feldrechner' if D else 'images per second on the field computer', fontsize=14.5); a.set_ylabel('Trefferquote (%)' if D else 'detection rate (%)', fontsize=14.5); a.tick_params(labelsize=12)


@_show
def graph(L='de', figsize=(11.5, 3.9)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 7.8)
    N = [(2.9, 'camera', 'liefert Bilder' if D else 'provides images', BLUE), (9.4, 'detector', 'findet Baumstämme' if D else 'finds tree trunks', PURPLE), (15.9, 'action', 'rechnet den Vorlauf' if D else 'computes lead time', ORANGE), (21.0, 'nozzle', 'schaltet' if D else 'switches', GREEN)]
    for x, t, u, c in N: ax.add_patch(Ellipse((x, 4.6), 4.6 if x < 20 else 3.6, 2.7, fc='white', ec=c, lw=3)); ax.text(x, 4.95, t, ha='center', va='center', fontsize=18, weight='bold', color=c, family='monospace'); ax.text(x, 4.05, u, ha='center', va='center', fontsize=12.6, color='#444')
    for a, b, t in ((5.25, 7.05, '/image'), (11.75, 13.55, '/detections'), (18.25, 19.15, '/spray')): pfeil(ax, (a, 4.6), (b, 4.6), '#666', 3); ax.text((a + b) / 2, 6.35, t, ha='center', va='center', fontsize=14.5, family='monospace', color='#0079A8', bbox=dict(fc='#EAF8FE', ec='#0079A8', boxstyle='round,pad=.3')); ax.plot([(a + b) / 2] * 2, [4.75, 5.95], color='#0079A8', lw=1.2, ls=':')
    ax.text(.5, 1.6, 'Ovale: Nodes (Programme)' if D else 'ovals: nodes (programs)', fontsize=14.5, va='center'); ax.text(.5, .8, 'Blau: Topics (Nachrichtenkanäle)' if D else 'blue: topics (message channels)', fontsize=14.5, va='center', color='#0079A8')
