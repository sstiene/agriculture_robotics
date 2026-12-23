"""Abbildungen für Kapitel 12: Vom Use-Case zur Architektur. Eigene Werke, DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _leer, _de

DUNKEL = '#5b6874'


@_show
def steckbrief(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    K = [('Auftrag', 'Job', 'Gras in den Gassen\n3 bis 8 mulchen', 'Mow the grass in\nalleys 3 to 8', BLUE),
         ('Ort', 'Place', 'Obstanlage, Gasse 2,5 m,\nKarte der Stämme vorhanden', 'Orchard, alley 2.5 m,\nmap of the trunks exists', GREEN),
         ('Ergebnis', 'Result', 'mindestens 80 %\nder Gasse gemulcht', 'at least 80% of the\nalley mown', ORANGE),
         ('Grenzen', 'Limits', 'höchstens 20 cm neben der\nSpur, kein Baum berührt', 'at most 20 cm off track,\nno tree touched', PURPLE),
         ('Abbruch', 'Abort', 'Position unsicher, Weg\nversperrt, Akku unter 20 %', 'Position uncertain, path\nblocked, battery below 20%', RED)]
    P = [(3.9, 6.6), (11.5, 6.6), (19.1, 6.6), (7.7, 2.3), (15.3, 2.3)]
    for (d, e, td, te, c), (x, y) in zip(K, P):
        ax.add_patch(FancyBboxPatch((x - 3.6, y - 1.75), 7.2, 3.5, boxstyle='round,pad=0,rounding_size=.2', fc='white', ec=c, lw=2.4))
        ax.add_patch(FancyBboxPatch((x - 3.6, y + .65), 7.2, 1.1, boxstyle='round,pad=0,rounding_size=.2', fc=c, ec=c, lw=2.4))
        ax.text(x, y + 1.2, d if D else e, ha='center', va='center', fontsize=17, weight='bold', color='white')
        ax.text(x, y - .55, td if D else te, ha='center', va='center', fontsize=14.5, color=INK, linespacing=1.25)


@_show
def bauplan(L='de', figsize=(11.5, 4.6)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2); HAT, EIN, SELBST = DUNKEL, BLUE, ORANGE
    kasten(ax, 12.6, 8.0, 8.6, 1.5, 'Ablauflogik' if D else 'Task logic', SELBST, 16, True, 'fahren, arbeiten, warten, abbrechen' if D else 'drive, work, wait, abort')
    kasten(ax, 2.7, 5.2, 4.6, 1.6, 'GNSS, IMU, Räder' if D else 'GNSS, IMU, wheels', HAT, 14, True)
    kasten(ax, 2.7, 2.5, 4.6, 1.6, 'LiDAR', HAT, 15, True)
    kasten(ax, 9.0, 5.2, 4.6, 1.7, 'Lokalisierung' if D else 'Localisation', EIN, 15.5, True, 'EKF, AMCL')
    kasten(ax, 15.0, 3.6, 4.4, 3.2, 'Nav2', EIN, 18, True, 'planen, folgen,\nanhalten' if D else 'plan, follow,\nstop')
    kasten(ax, 20.8, 3.0, 3.6, 1.6, 'Fahrwerk' if D else 'Chassis', HAT, 14.5, True)
    kasten(ax, 20.8, 5.75, 3.6, 1.4, 'Mulcher-Node' if D else 'Mower node', SELBST, 14, True)
    kasten(ax, 20.8, 8.0, 3.6, 1.4, 'Mulchwerk' if D else 'Mower deck', HAT, 14.5, True)
    pfeil(ax, (5.05, 5.2), (6.65, 5.2)); pfeil(ax, (5.05, 2.9), (7.4, 4.3)); pfeil(ax, (5.05, 2.5), (12.75, 2.5))
    pfeil(ax, (11.35, 4.9), (12.75, 4.5)); pfeil(ax, (17.25, 3.0), (18.95, 3.0))
    pfeil(ax, (14.4, 7.2), (14.4, 5.25), SELBST); pfeil(ax, (15.6, 5.25), (15.6, 7.2), BLUE)
    pfeil(ax, (16.6, 7.2), (18.95, 6.0), SELBST); pfeil(ax, (20.8, 6.5), (20.8, 7.25), SELBST)
    T = lambda x, y, s, **k: ax.text(x, y, s, fontsize=12.5, color='#444', va='center', **k)
    T(14.2, 6.2, 'Ziel' if D else 'goal', ha='right'); T(15.8, 5.85, 'Status' if D else 'status', ha='left'); T(9, 2.1, 'Abstände' if D else 'distances', ha='center'); T(12.45, 5.55, 'Position' if D else 'position', ha='center'); T(18.1, 2.5, 'Tempo' if D else 'speed', ha='center')
    for x, c, d, e in ((1.2, HAT, 'vorhanden', 'exists'), (6.4, EIN, 'fertiges Paket, von uns eingestellt', 'ready-made package, tuned by us'), (16.2, SELBST, 'von uns geschrieben', 'written by us')):
        ax.add_patch(Rectangle((x, .42), .7, .5, fc=c)); ax.text(x + 1, .66, d if D else e, va='center', fontsize=14)


@_show
def vertrag(L='de', figsize=(11.5, 4.3)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.6)
    kasten(ax, 2.8, 4.3, 4.9, 2.6, 'LiDAR-Treiber' if D else 'Lidar driver', DUNKEL, 15.5, True, 'sendet' if D else 'publishes'); kasten(ax, 20.2, 4.3, 4.9, 2.6, 'Kostenkarte' if D else 'Costmap', BLUE, 15.5, True, 'empfängt' if D else 'subscribes')
    pfeil(ax, (5.35, 4.3), (6.6, 4.3), INK, 3); pfeil(ax, (16.4, 4.3), (17.65, 4.3), INK, 3)
    ax.add_patch(FancyBboxPatch((6.7, .35), 9.6, 7.9, boxstyle='round,pad=0,rounding_size=.2', fc='#F5F8FA', ec=INK, lw=2))
    Z = [('Name', 'Name', '/scan', '/scan'), ('Nachrichtentyp', 'Message type', 'LaserScan', 'LaserScan'), ('Bezug', 'Frame', 'laser', 'laser'), ('Einheit', 'Unit', 'Meter, Radiant', 'metres, radians'), ('Rate', 'Rate', '10 Hz', '10 Hz'), ('Zustellung', 'Delivery', 'best effort', 'best effort')]
    for i, (d, e, vd, ve) in enumerate(Z):
        y = 7.5 - i * 1.27; ax.text(7.2, y, d if D else e, fontsize=15, va='center', color='#444'); ax.text(11.4, y, vd if D else ve, fontsize=15.5, va='center', weight='bold', color=INK)
        if i < 5: ax.plot([7.1, 15.9], [y - .63] * 2, color='#d3dae0', lw=1.2)


@_show
def rahmen(L='de', figsize=(11.5, 4.3)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.6)
    K = [('map', 'die Anlage', 'the orchard', GREEN), ('odom', 'der Startpunkt', 'the starting point', PURPLE), ('base_link', 'der Roboter', 'the robot', BLUE), ('laser', 'der Sensor', 'the sensor', ORANGE)]
    Q = [('Lokalisierung\n(AMCL)', 'Localisation\n(AMCL)', 'springt, driftet nicht', 'jumps, no drift'), ('Odometrie\n(EKF)', 'Odometry\n(EKF)', 'glatt, driftet', 'smooth, drifts'), ('Messung mit\ndem Maßband', 'Measured with\na tape', 'fest', 'fixed')]
    X = [2.6, 8.5, 14.5, 20.4]
    for (n, d, e, c), x in zip(K, X): kasten(ax, x, 6.4, 3.7, 2.0, n, c, 17, True, d if D else e)
    for i, (d, e, a, b) in enumerate(Q):
        m = (X[i] + X[i + 1]) / 2; pfeil(ax, (X[i] + 1.9, 6.4), (X[i + 1] - 1.9, 6.4), INK, 3); ax.plot([m, m], [6.1, 4.3], color='#999', lw=1.5, ls=':')
        ax.text(m, 3.45, d if D else e, ha='center', va='center', fontsize=15, weight='bold'); ax.text(m, 2.0, a if D else b, ha='center', va='center', fontsize=14, color='#444')
    ax.text(11.5, .6, 'Fehlt ein Glied, weiß niemand, wo das Gemessene liegt.' if D else 'If one link is missing, nobody knows where the measurement is.', ha='center', va='center', fontsize=14.5, color=RED)


@_show
def stufen(L='de', figsize=(11.5, 4.6)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2)
    S = [('Fernsteuern', 'Remote control', 'Not-Halt stoppt\nsofort', 'emergency stop\nworks at once'), ('Position', 'Position', 'höchstens 10 cm\ndaneben', 'at most 10 cm\noff'), ('Anhalten', 'Stopping', '10 von 10-mal\nvor dem Karton', '10 out of 10 times\nbefore the box'),
         ('Zielfahrt', 'Go to goal', 'drei Punkte\nangefahren', 'three points\nreached'), ('Gasse', 'Alley', 'höchstens 20 cm\nneben der Spur', 'at most 20 cm\noff track'), ('Arbeiten', 'Working', '80 % der Gasse\ngemulcht', '80% of the\nalley mown')]
    C = [DUNKEL, GREEN, RED, BLUE, PURPLE, ORANGE]
    for i, ((d, e, td, te), c) in enumerate(zip(S, C)):
        x, h = .4 + i * 3.72, 3.3 + i * .82
        ax.add_patch(Rectangle((x, .3), 3.6, h, fc=c, alpha=.13)); ax.add_patch(Rectangle((x, h - .8), 3.6, 1.1, fc=c))
        ax.text(x + 1.8, h - .25, f'{i + 1} {d if D else e}', ha='center', va='center', fontsize=13.5, weight='bold', color='white'); ax.text(x + 1.8, h - 1.75, td if D else te, ha='center', va='center', fontsize=13, linespacing=1.2)
    draufsicht(ax, 20.8, 8.75, .95); ax.text(.5, 8.6, 'Test bestanden? Dann eine Stufe höher.' if D else 'Test passed? Then one step up.', fontsize=15.5, va='center', weight='bold')
