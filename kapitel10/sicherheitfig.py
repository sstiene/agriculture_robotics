# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 10. Grundlage: agrarfig.py. DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _de, _leer


@_show
def iso18497(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    N = [('Teil 1' if D else 'Part 1', 'Grundsätze' if D else 'Principles', 'Wie gestaltet man die\nMaschine, und was\nheißt welcher Begriff?' if D else 'How to design the\nmachine and what does\neach term mean?', '#5b6874'), ('Teil 2' if D else 'Part 2', 'Hindernisse' if D else 'Obstacles', 'Wie schützt sie sich und\nandere vor dem\nZusammenstoß?' if D else 'How does it protect\nitself and others from\ncollision?', RED), ('Teil 3' if D else 'Part 3', 'Betriebszone' if D else 'Operating zone', 'Wie bleibt sie in\nihrem Gebiet?' if D else 'How does it stay\nwithin its area?', BLUE), ('Teil 4' if D else 'Part 4', 'Nachweis' if D else 'Verification', 'Wie prüft man,\nob das alles stimmt?' if D else 'How do you check\nthat all this is true?', GREEN)]
    for i, (n, t, u, c) in enumerate(N):
        x = .4 + 5.65 * i; ax.add_patch(FancyBboxPatch((x, .5), 5.25, 8.0, boxstyle='round,pad=0,rounding_size=.2', fc='#F8FAFC', ec=c, lw=3)); m = x + 2.62; ax.text(m, 7.85, n, ha='center', va='center', fontsize=14.5, color='#555'); ax.text(m, 7.0, t, ha='center', va='center', fontsize=18, weight='bold', color=c); ax.text(m, 1.75, u, ha='center', va='center', fontsize=13, linespacing=1.2)
        if i == 0: ax.add_patch(Rectangle((m - 1.1, 3.6), 2.2, 2.6, fc='white', ec=c, lw=2.5)); [ax.plot([m - .75, m + (.75 if k != 3 else .2)], [5.7 - .5 * k] * 2, color=c, lw=2.5) for k in range(4)]
        if i == 1: draufsicht(ax, m - 1.0, 4.9, 1.0); ax.add_patch(Wedge((m - .4, 4.9), 2.0, -35, 35, fc=RED, alpha=.2)); ax.add_patch(Circle((m + 1.75, 5.5), .27, fc='#e0b08a')); ax.add_patch(FancyBboxPatch((m + 1.45, 4.1), .6, 1.05, boxstyle='round,pad=0,rounding_size=.15', fc=BLUE))
        if i == 2: ax.add_patch(Polygon([(m - 2.1, 3.7), (m + 1.8, 3.5), (m + 2.1, 5.9), (m - 1.7, 6.2)], fc='#EAF4E4', ec=BLUE, lw=3, ls='--')); draufsicht(ax, m + .2, 4.85, 1.0)
        if i == 3: ax.add_patch(Circle((m, 4.9), 1.2, fc=c)); ax.plot([m - .55, m - .1, m + .65], [4.9, 4.4, 5.5], color='white', lw=7, solid_capstyle='round')


@_show
def nachweis(L='de', figsize=(11.5, 4.4)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.8)
    for y, t, m, v, c in ((6.2, 'Schaltleiste' if D else 'Bumper', 'Schalter offen\noder zu' if D else 'switch open\nor closed', 'zählbar: Millionen Schaltspiele' if D else 'countable: millions of cycles', GREEN), (2.1, 'Kamera mit KI' if D else 'Camera with AI', 'Millionen gelernter\nZahlen' if D else 'millions of learned\nnumbers', 'offen: Welche Bilder fehlten?' if D else 'open: which images were missing?', RED)):
        kasten(ax, 2.9, y, 4.8, 2.0, t, '#5b6874', 16); kasten(ax, 9.4, y, 5.4, 2.0, m, c, 15, voll=True); kasten(ax, 15.4, y, 3.8, 2.0, 'Antrieb aus' if D else 'Drive off', '#5b6874', 15.5); pfeil(ax, (5.35, y), (6.65, y)); pfeil(ax, (12.15, y), (13.45, y)); ax.text(20.3, y, '✓' if c == GREEN else '?', ha='center', va='center', fontsize=62, weight='bold', color=c, family='DejaVu Sans'); ax.text(9.4, y - 1.6, v, ha='center', va='center', fontsize=14.5, color=c, weight='bold')
    ax.text(2.9, 8.2, 'Sensor', ha='center', va='center', fontsize=15, color='#666'); ax.text(9.4, 8.2, 'Logik' if D else 'Logic', ha='center', va='center', fontsize=15, color='#666'); ax.text(15.4, 8.2, 'Aktor' if D else 'Actuator', ha='center', va='center', fontsize=15, color='#666'); ax.text(20.3, 8.2, 'Nachweis' if D else 'Proof', ha='center', va='center', fontsize=15, color='#666')


@_show
def verordnung(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    ax.add_patch(Rectangle((.5, 6.6), 10.4, .75, fc='#9aa5b1')); ax.add_patch(Rectangle((11.1, 6.6), 11.4, .75, fc=BLUE)); ax.text(5.7, 6.97, 'Maschinenrichtlinie 2006/42/EG' if D else 'Machinery Directive 2006/42/EC', ha='center', va='center', color='white', fontsize=15, weight='bold'); ax.text(16.8, 6.97, 'Maschinenverordnung (EU) 2023/1230' if D else 'Machinery Regulation (EU) 2023/1230', ha='center', va='center', color='white', fontsize=15, weight='bold'); ax.plot([11, 11], [6.2, 7.9], color=RED, lw=4); ax.text(11, 8.4, '20. Januar 2027' if D else '20 January 2027', ha='center', va='center', fontsize=17, weight='bold', color=RED)
    N = [('Autonome mobile\nMaschinen' if D else 'Autonomous mobile\nmachinery', 'eigene Anforderungen,\nauch an die Aufsicht' if D else 'own requirements,\nincluding supervision', GREEN), ('Lernende\nSicherheitsfunktionen' if D else 'Self-evolving safety\nfunctions', 'Prüfung durch\nunabhängige Stelle' if D else 'assessment by an\nindependent body', PURPLE), ('Schutz vor\nManipulation' if D else 'Protection against\ntampering', 'Software und\nVerbindungen' if D else 'software and\nconnections', ORANGE), ('Gilt direkt' if D else 'Applies directly', 'in allen EU-Staaten,\nohne nationales Gesetz' if D else 'in all EU states,\nwithout national law', BLUE)]
    for i, (t, u, c) in enumerate(N): x = 3.15 + 5.6 * i; ax.add_patch(FancyBboxPatch((x - 2.6, .7), 5.2, 4.6, boxstyle='round,pad=0,rounding_size=.2', fc='white', ec=c, lw=3)); ax.text(x, 3.95, t, ha='center', va='center', fontsize=15.5, weight='bold', color=c, linespacing=1.15); ax.text(x, 1.95, u, ha='center', va='center', fontsize=13.5, linespacing=1.2)


@_show
def strasse(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    ax.add_patch(Rectangle((0, 0), 23, 9, fc='#F4F2EC'))
    for x, n in ((.6, 'A'), (14.4, 'B')): ax.add_patch(Rectangle((x, 4.2), 8, 4.2, fc='#C6E0B4', ec='#6b8f55', lw=2)); [ax.plot([x + .3, x + 7.7], [y, y], color='#A9C99A', lw=2) for y in np.arange(4.7, 8.2, .6)]
    ax.add_patch(Rectangle((0, 1.2), 23, 2.2, fc='#7a828a')); [ax.add_patch(Rectangle((x, 2.22), 1.1, .16, fc='white')) for x in np.arange(.5, 23, 2.2)]
    draufsicht(ax, 4.8, 6.4, 1.7); ax.text(4.6, 7.85, 'Feld A: autonom erlaubt' if D else 'Field A: autonomy allowed', ha='center', va='center', fontsize=16, weight='bold', color='#12734c', bbox=dict(fc='white', ec='none', alpha=.8)); ax.text(18.4, 7.85, 'Feld B: autonom erlaubt' if D else 'Field B: autonomy allowed', ha='center', va='center', fontsize=16, weight='bold', color='#12734c', bbox=dict(fc='white', ec='none', alpha=.8))
    pfeil(ax, (8.0, 4.6), (10.4, 3.0), RED, 4, ls='--'); ax.add_patch(Circle((11.5, 5.7), 1.35, fc='white', ec=RED, lw=9)); draufsicht(ax, 11.55, 5.7, .72); ax.plot([10.6, 12.4], [4.8, 6.6], color=RED, lw=7, zorder=20)
    ax.text(11.5, .6, 'Öffentliche Straße: heute nur auf dem Anhänger oder mit Fahrer' if D else 'Public road: today only on a trailer or with a driver', ha='center', va='center', fontsize=16.5, weight='bold', color=RED)


@_show
def haftung(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    kasten(ax, 11.5, 4.5, 5.6, 2.2, 'Schaden' if D else 'Damage', RED, 20, voll=True, unter='Wer trägt ihn?' if D else 'Who bears it?')
    N = [(3.9, 7.2, 'Hersteller' if D else 'Manufacturer', 'Produkt fehlerfrei,\nauch die Software' if D else 'product free of defects,\nincluding the software', BLUE), (19.1, 7.2, 'Betreiber' if D else 'Operator', 'richtig einsetzen,\nwarten, beaufsichtigen' if D else 'use correctly,\nmaintain, supervise', GREEN), (3.9, 1.8, 'Zulieferer' if D else 'Supplier', 'Sensoren, KI-Modell,\nUpdates' if D else 'sensors, AI model,\nupdates', PURPLE), (19.1, 1.8, 'Versicherer' if D else 'Insurer', 'deckt das Risiko, wenn\nBedingungen erfüllt sind' if D else 'covers the risk if\nconditions are met', ORANGE)]
    for x, y, t, u, c in N: kasten(ax, x, y, 6.6, 2.6, t, c, 17.5, unter=u); s = 1 if x < 10 else -1; pfeil(ax, (x + s * 3.4, y - (.3 if y > 5 else -.3)), (11.5 - s * 2.9, 4.5 + (.6 if y > 5 else -.6)), c, 3.2)
