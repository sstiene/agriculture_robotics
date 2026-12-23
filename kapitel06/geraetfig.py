# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 6. Grundlage: agrarfig.py. DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _de, _leer


@_show
def terminals(L='de', figsize=(11.5, 4.4)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.8); C = [RED, ORANGE, GREEN, PURPLE]
    G = ['Presse', 'Spritze', 'Drille', 'Streuer'] if D else ['Baler', 'Sprayer', 'Drill', 'Spreader']
    for x0, t, isb in ((.4, 'Früher: ein Terminal je Gerät' if D else 'Before: one terminal per implement', False), (12.0, 'ISOBUS: ein Terminal für alle' if D else 'ISOBUS: one terminal for all', True)):
        ax.text(x0 + 5.3, 8.25, t, ha='center', va='center', fontsize=17, weight='bold', color='#12734c' if isb else RED)
        ax.add_patch(FancyBboxPatch((x0, 3.9), 10.6, 3.7, boxstyle='round,pad=0,rounding_size=.3', fc='#F3F7FE', ec='#9fb3c8', lw=2)); ax.text(x0 + .3, 7.2, 'Kabine' if D else 'Cab', fontsize=13.5, color='#555', va='center')
        for i, (g, c) in enumerate(zip(G, C)):
            x = x0 + 1.35 + 2.63 * i; kasten(ax, x, 1.0, 2.3, 1.2, g, c, 14.5, voll=True)
            if not isb: ax.add_patch(FancyBboxPatch((x - .95, 4.6), 1.9, 1.9, boxstyle='round,pad=0,rounding_size=.12', fc='#222', ec=c, lw=3.5)); ax.text(x, 5.55, ['A7', '12.4', '3.1', '88'][i], color=c, ha='center', va='center', fontsize=17, weight='bold'); ax.plot([x, x], [1.6, 4.6], color=c, lw=3)
            else: ax.plot([x, x], [1.6, 2.7], color=c, lw=3)
        if isb: ax.plot([x0 + 1.35, x0 + 1.35 + 7.89], [2.7, 2.7], color='#12734c', lw=7, solid_capstyle='round'); ax.plot([x0 + 5.3] * 2, [2.7, 4.6], color='#12734c', lw=7); ax.text(x0 + 5.7, 3.3, 'ISOBUS', color='#12734c', fontsize=15, weight='bold', va='center'); ax.add_patch(FancyBboxPatch((x0 + 3.3, 4.6), 4, 2.3, boxstyle='round,pad=0,rounding_size=.12', fc='#222', ec='#12734c', lw=3.5)); ax.text(x0 + 5.3, 5.75, 'Universal\nTerminal', color='white', ha='center', va='center', fontsize=16, weight='bold')


@_show
def funktionen(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    Z = [('UT', 'Bedienen' if D else 'Operate', 'zeigt die Oberfläche\ndes Geräts' if D else 'shows the implement’s\ninterface', '#5b6874'), ('TECU', 'Informieren' if D else 'Inform', 'Traktor meldet Tempo\nund Zapfwelle' if D else 'tractor reports speed\nand PTO', '#5b6874'), ('TC-BAS', 'Summieren' if D else 'Add up', 'dokumentiert Fläche\nund Menge' if D else 'records area\nand amount', PURPLE),
         ('TC-SC', 'Schalten' if D else 'Switch', 'Teilbreiten an und aus,\nje nach Position' if D else 'sections on and off\nby position', ORANGE), ('TC-GEO', 'Dosieren' if D else 'Dose', 'Menge nach Karte,\nje nach Ort' if D else 'rate from a map,\nby location', ORANGE), ('TIM', 'Steuern' if D else 'Control', 'Gerät steuert\nden Traktor' if D else 'implement controls\nthe tractor', RED)]
    for i, (k, t, u, c) in enumerate(Z):
        x, h = .35 + 3.75 * i, 2.7 + .78 * i; ax.add_patch(FancyBboxPatch((x, .9), 3.5, h, boxstyle='round,pad=0,rounding_size=.15', fc=c)); ax.text(x + 1.75, .9 + h - .7, k, ha='center', va='center', color='white', fontsize=19, weight='bold'); ax.text(x + 1.75, 2.0, u, ha='center', va='center', color='white', fontsize=11.6, linespacing=1.1); ax.text(x + 1.75, 1.35 + h, t, ha='center', va='center', fontsize=15.5, weight='bold', color=c)
    pfeil(ax, (.5, .4), (22.5, .4), INK, 2.5); ax.text(.5, 8.3, 'Je weiter rechts, desto mehr entscheidet die Technik' if D else 'The further right, the more the technology decides', fontsize=15.5, color='#444', va='center')


@_show
def hacke(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    ax.add_patch(Rectangle((0, 1.1), 13.4, .4, fc='#B79A78')); d = .75
    for i, x in enumerate((2.3, 6.7, 11.1)):
        for s in (-1, 1): ax.add_patch(Ellipse((x + s * .42, 2.05), .95, .42, angle=s * 28, fc='#2e8b57'))
        ax.plot([x, x], [1.5, 2.1], color='#2e8b57', lw=4)
    ax.add_patch(Rectangle((.6, 5.6), 12.2, .5, fc='#7a8791')); ax.text(6.7, 6.6, 'fester Rahmen am Traktor' if D else 'fixed frame on the tractor', ha='center', fontsize=13.5, color='#555')
    ax.add_patch(Rectangle((.9 + d - .55, 4.7), 11.6, .45, fc=ORANGE)); ax.text(1.0, 4.15, 'Verschieberahmen' if D else 'side-shift frame', fontsize=13.5, color='#B35C0C', weight='bold', va='center'); pfeil(ax, (5.6, 5.36), (7.8, 5.36), RED, 3.5, '<|-|>')
    for x in (4.5, 8.9): ax.plot([x, x], [1.75, 4.7], color='#444', lw=5); ax.add_patch(Polygon([(x - 1.15, 1.45), (x, 1.95), (x + 1.15, 1.45)], fc='#444'))
    ax.add_patch(Rectangle((6.35, 3.95), .7, .75, fc=INK)); ax.add_patch(Polygon([(6.7, 3.95), (4.9, 1.5), (8.5, 1.5)], fc=CYAN, alpha=.22)); ax.text(7.25, 4.3, 'Kamera' if D else 'Camera', fontsize=13.5, va='center', weight='bold'); ax.text(6.7, .55, 'Blick von hinten' if D else 'view from behind', ha='center', va='center', fontsize=13, color='#666')
    K = [(7.6, 'Kamera sieht die Reihe' if D else 'Camera sees the row', BLUE), (5.55, 'Rechner misst den Versatz' if D else 'Computer measures the offset', PURPLE), (3.5, 'Zylinder schiebt den Rahmen' if D else 'Cylinder shifts the frame', ORANGE), (1.45, 'Messer stehen wieder richtig' if D else 'Blades are back in place', GREEN)]
    for y, t, c in K: kasten(ax, 18.3, y, 7.6, 1.15, t, c, 14.2)
    for y in (7.6, 5.55, 3.5): pfeil(ax, (18.3, y - .6), (18.3, y - 1.45))
    ax.plot([22.1, 22.7, 22.7, 22.7], [1.45, 1.45, 4, 7.6], color='#777', lw=2.5); pfeil(ax, (22.7, 7.6), (22.1, 7.6))


@_show
def bus(L='de', figsize=(11.5, 4.4)):
    fig, ax = _leer(figsize, 23, 8.8)
    D = L == 'de'
    Z = [(7.2, 'Anwendung' if D else 'Application', 'Was wird gesagt?' if D else 'What is said?', ['Terminal, Auftrag' if D else 'terminal, task', 'Navigation, Erkennung' if D else 'navigation, detection'], PURPLE), (4.4, 'Protokoll' if D else 'Protocol', 'In welcher Sprache?' if D else 'In which language?', ['ISOBUS (ISO 11783)', 'ROS 2 (DDS)'], BLUE), (1.6, 'Leitung' if D else 'Wire', 'Worüber?' if D else 'Over what?', ['CAN-Bus' if D else 'CAN bus', 'Ethernet'], GREEN)]
    for y, t, u, b, c in Z:
        ax.text(.4, y + .3, t, fontsize=17, weight='bold', color=c, va='center'); ax.text(.4, y - .45, u, fontsize=13.5, color='#555', va='center')
        kasten(ax, 9.6, y, 6.6, 1.7, b[0], c, 15.5, voll=True); kasten(ax, 18.4, y, 6.6, 1.7, b[1], c, 15.5)
    for x in (9.6, 18.4):
        for y in (5.8, 3.0): pfeil(ax, (x, y - .5), (x, y + .5), '#777', 2.2, '<|-|>')
    ax.text(9.6, .25, 'kleine Datenmengen, robust: Traktor und Gerät' if D else 'little data, robust: tractor and implement', ha='center', fontsize=13); ax.text(18.4, .25, 'große Datenmengen: Kamera, LiDAR' if D else 'large amounts of data: camera, lidar', ha='center', fontsize=13)
