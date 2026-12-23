# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 11. Grundlage: agrarfig.py. Alle Daten sind Beispieldaten. DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _de, _leer, _baum


@_show
def aufzeichnung(L='de', figsize=(11.5, 4.5)):
    """Ein Arbeitsgang als Karte und als Tabelle."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9); r = np.random.default_rng(3)
    ax.add_patch(Rectangle((.5, .9), 10.2, 7.2, fc='#EAF4E4', ec='#6b8f55', lw=2))
    for i in range(6):
        y = 1.6 + 1.15 * i; luecke = i == 3
        for k in range(24):
            x = 1.0 + k * .385; c = plt.cm.YlGn(.35 + .5 * np.clip(.5 + .4 * np.sin(k / 5 + i) + r.normal(0, .06), 0, 1))
            if luecke and 13 <= k < 17: c = 'white'
            ax.add_patch(Rectangle((x, y - .36), .385, .72, fc=c, ec='none'))
    ax.add_patch(Rectangle((1.0 + 13 * .385, 5.05 - .36), 4 * .385, .72, fc='none', ec=RED, lw=3)); ax.text(5.6, 8.5, 'Karte: Schnitthöhe je Stelle' if D else 'Map: cutting height at each spot', ha='center', va='center', fontsize=15.5, weight='bold')
    ax.text(5.6, .42, 'rot: ausgelassen, Hindernis' if D else 'red: skipped, obstacle', ha='center', va='center', fontsize=13.5, color=RED)
    Z = [('Wer' if D else 'Who', 'Mulcher 3, Auftrag 118' if D else 'Mulcher 3, job 118'), ('Wann' if D else 'When', '14.05.2026, 08:12 bis 10:47' if D else '14 May 2026, 08:12 to 10:47'), ('Wo' if D else 'Where', 'Anlage Nord, Reihen 1 bis 6' if D else 'North orchard, rows 1 to 6'), ('Was' if D else 'What', 'Mulchen, Soll 6 cm' if D else 'Mulching, target 6 cm'), ('Wie viel' if D else 'How much', '1,3 ha, 5,8 kWh' if D else '1.3 ha, 5.8 kWh'), ('Besonderes' if D else 'Special', '5 m ausgelassen' if D else '5 m skipped')]
    ax.text(17, 8.5, 'Tabelle: der Nachweis' if D else 'Table: the record', ha='center', va='center', fontsize=15.5, weight='bold')
    for i, (a, b) in enumerate(Z): y = 7.5 - 1.2 * i; ax.add_patch(Rectangle((11.6, y - .6), 10.9, 1.2, fc='#F3F7FA' if i % 2 == 0 else 'white')); ax.text(11.9, y, a, va='center', fontsize=15, weight='bold', color=BLUE if i < 5 else RED); ax.text(15.1, y, b, va='center', fontsize=15)


@_show
def datenfluss(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    N = [(4.2, 6.6, 'Maschine' if D else 'Machine', 'misst und zeichnet auf' if D else 'measures and records', ORANGE), (18.8, 6.6, 'Betriebssoftware' if D else 'Farm software', 'sammelt alle Arbeiten' if D else 'collects all work', BLUE), (18.8, 2.0, 'Mensch' if D else 'Human', 'bewertet und plant' if D else 'evaluates and plans', PURPLE), (4.2, 2.0, 'Neuer Auftrag' if D else 'New job', 'mit angepasster Karte' if D else 'with an adapted map', GREEN)]
    for x, y, t, u, c in N: kasten(ax, x, y, 6.8, 2.4, t, c, 18, voll=True, unter=u)
    pfeil(ax, (7.8, 6.6), (15.2, 6.6), INK, 3); pfeil(ax, (18.8, 5.3), (18.8, 3.3), INK, 3); pfeil(ax, (15.2, 2.0), (7.8, 2.0), INK, 3); pfeil(ax, (4.2, 3.3), (4.2, 5.3), INK, 3)
    ax.text(11.5, 7.3, 'was war (ISO-XML)' if D else 'what happened (ISO-XML)', ha='center', va='center', fontsize=15); ax.text(11.5, 1.3, 'was werden soll (ISO-XML)' if D else 'what should happen (ISO-XML)', ha='center', va='center', fontsize=15)
    ax.text(11.5, 4.3, 'Aus der Arbeit von heute\nwird der Plan für morgen' if D else "Today's work becomes\ntomorrow's plan", ha='center', va='center', fontsize=18, weight='bold', color='#444', linespacing=1.25)


@_show
def datenhoheit(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    kasten(ax, 3.3, 4.5, 5.6, 2.4, 'Landwirt' if D else 'Farmer', GREEN, 18, voll=True, unter='nutzt die Maschine' if D else 'uses the machine'); kasten(ax, 11.5, 7.2, 6.0, 2.2, 'Maschinendaten' if D else 'Machine data', '#5b6874', 17, voll=True, unter='entstehen bei der Arbeit' if D else 'created during work'); kasten(ax, 19.6, 4.5, 5.6, 2.4, 'Hersteller' if D else 'Manufacturer', BLUE, 18, voll=True, unter='betreibt oft die Cloud' if D else 'often runs the cloud'); kasten(ax, 11.5, 1.6, 6.0, 2.2, 'Dritte' if D else 'Third parties', PURPLE, 17, voll=True, unter='Beratung, Software' if D else 'advisers, software')
    pfeil(ax, (8.4, 6.9), (4.6, 5.85), GREEN, 3.5); ax.text(4.6, 7.75, 'Recht auf Zugang' if D else 'right of access', ha='center', va='center', fontsize=15, weight='bold', color='#12734c')
    pfeil(ax, (14.6, 6.9), (18.4, 5.85), BLUE, 3.5, ls='--'); ax.text(18.5, 7.75, 'nur mit Vertrag' if D else 'only with a contract', ha='center', va='center', fontsize=15, weight='bold', color=BLUE)
    pfeil(ax, (4.6, 3.15), (8.4, 1.9), PURPLE, 3.5); ax.text(4.2, 1.35, 'Landwirt entscheidet\nüber Weitergabe' if D else 'farmer decides\non sharing', ha='center', va='center', fontsize=15, weight='bold', color=PURPLE)
    ax.text(11.5, 4.45, 'EU Data Act', ha='center', va='center', fontsize=22, weight='bold', color='#444'); ax.text(11.5, 3.55, 'seit September 2025' if D else 'since September 2025', ha='center', va='center', fontsize=14.5, color='#444')


@_show
def arbeitstag(L='de', figsize=(11.5, 4.5)):
    """Zwei Zeitleisten von 6 bis 20 Uhr."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9); X = lambda h: 3.4 + (h - 6) / 14 * 19
    T = dict(f=('Mulchen fahren' if D else 'Driving the mulcher', ORANGE), p=('Pause' if D else 'Break', '#c9d1d8'), b=('Büro' if D else 'Office', BLUE), o=('Obst und Bäume' if D else 'Fruit and trees', GREEN), l=('Kontrolle' if D else 'Checks', PURPLE), s=('Störung' if D else 'Fault', RED))
    for y, n, B in ((6.3, 'Heute' if D else 'Today', [(7, 12, 'f'), (12, 13, 'p'), (13, 17, 'f'), (17, 19, 'b')]), (3.4, 'Mit Robotern' if D else 'With robots', [(7, 8, 'l'), (8, 10.4, 'o'), (10.4, 11, 's'), (11, 12, 'o'), (12, 13, 'p'), (13, 16, 'o'), (16, 17, 'b')])):
        ax.text(.2, y, n.replace(' ', '\n'), va='center', fontsize=16.5, weight='bold')
        for a, b, k in B: t, c = T[k]; ax.add_patch(Rectangle((X(a) + .03, y - .75), X(b) - X(a) - .06, 1.5, fc=c)); (ax.text((X(a) + X(b)) / 2, y, t, ha='center', va='center', color='white', fontsize=14, weight='bold') if b - a >= 2 else None)
    ax.add_patch(Rectangle((X(7), 1.75), X(19.5) - X(7), .55, fc=ORANGE, alpha=.45)); ax.text((X(7) + X(19.5)) / 2, 2.02, 'Mulcher arbeiten' if D else 'mulchers working', ha='center', va='center', fontsize=13.5)
    for h in range(6, 21, 2): ax.text(X(h), 1.05, f'{h} Uhr' if D else f'{h}:00', ha='center', va='center', fontsize=13, color='#555'); ax.plot([X(h)] * 2, [1.4, 7.2], color='#ddd', lw=1, zorder=0)
    for i, k in enumerate(('l', 's', 'p', 'b')): x = 7.0 + 3.6 * i; ax.add_patch(Rectangle((x, 7.95), .55, .5, fc=T[k][1])); ax.text(x + .75, 8.2, T[k][0], va='center', fontsize=14)


@_show
def ausblick(L='de', figsize=(11.5, 4.5)):
    """Vernetztes System: Drohne, Bodenroboter, Agent, Mensch."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    ax.add_patch(Rectangle((0, 0), 23, 2.6, fc='#C6E0B4')); ax.add_patch(Rectangle((0, 2.6), 23, 6.4, fc='#F3F8FC'))
    for x in (1.2, 21.6): _baum(ax, x, 1.0, .62)
    x, y = 4.7, 7.2; [(ax.plot([x, x + s * 1.1], [y, y + .35], color='#333', lw=4), ax.add_patch(Ellipse((x + s * 1.1, y + .55), 1.3, .18, fc='#555'))) for s in (-1, 1)]; ax.add_patch(FancyBboxPatch((x - .5, y - .3), 1.0, .6, boxstyle='round,pad=0,rounding_size=.15', fc=BLUE)); ax.add_patch(Polygon([(x - .2, y - .35), (x + .2, y - .35), (x + 1.7, 2.6), (x - 1.7, 2.6)], fc=CYAN, alpha=.18)); ax.text(x, 8.45, 'Drohne: sieht' if D else 'Drone: sees', ha='center', va='center', fontsize=16.5, weight='bold', color=BLUE)
    for k, xx in enumerate((8.6, 11.6, 14.6)): draufsicht(ax, xx, 1.45, .85)
    ax.text(11.6, .4, 'Bodenroboter: arbeiten' if D else 'Ground robots: work', ha='center', va='center', fontsize=16.5, weight='bold', color='#C2640F')
    kasten(ax, 11.6, 5.6, 5.4, 2.2, 'KI-Agent' if D else 'AI agent', PURPLE, 18, voll=True, unter='schlägt vor' if D else 'suggests'); kasten(ax, 18.9, 5.6, 5.0, 2.2, 'Mensch' if D else 'Human', GREEN, 18, voll=True, unter='entscheidet' if D else 'decides')
    pfeil(ax, (5.7, 6.9), (8.8, 6.1), INK, 2.8); pfeil(ax, (14.4, 5.95), (16.3, 5.95), INK, 2.8); pfeil(ax, (16.3, 5.25), (14.4, 5.25), INK, 2.8); pfeil(ax, (11.2, 4.4), (11.2, 2.6), INK, 2.8); pfeil(ax, (12.0, 2.6), (12.0, 4.4), INK, 2.8)
    ax.text(10.95, 3.45, 'Aufträge' if D else 'jobs', ha='right', va='center', fontsize=14); ax.text(12.25, 3.45, 'Ergebnisse' if D else 'results', ha='left', va='center', fontsize=14); ax.text(7.55, 6.95, 'Karte' if D else 'map', ha='center', va='center', fontsize=14)
