# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 1 (Vorlage). Alle Abbildungen sind Code -> eigene Werke, DE/EN (Parameter L).
Als „schematisch“ oder „Beispielwerte“ markierte Zahlen illustrieren Zusammenhänge und sind keine Messergebnisse."""
import numpy as np
import matplotlib.pyplot as plt
import functools

plt.rcParams.update({
    'font.family': 'sans-serif', 'font.sans-serif': ['Arial', 'Liberation Sans', 'DejaVu Sans'],
    'font.size': 13, 'svg.fonttype': 'path', 'mathtext.fontset': 'cm',
    'axes.spines.top': False, 'axes.spines.right': False,
})
BLUE, ORANGE, GREEN, RED, GREY, PURPLE, CYAN = '#2F6FDF', '#E67E22', '#1f9d6b', '#D62728', '#888888', '#8E44AD', '#00B0F0'


def _show(f):
    @functools.wraps(f)
    def w(*a, **k):
        f(*a, **k); plt.show()
    return w


def _de(lang, de, en):
    return de if lang == 'de' else en


@_show
def beispiel_kurve(L='de', figsize=(6.4, 4)):
    """Platzhalter-Abbildung: schematische Kurve mit Beispielwerten."""
    rng = np.random.default_rng(1)
    x = np.linspace(0, 10, 25)
    y = 2 + 0.8 * x + rng.normal(0, 0.8, x.size)
    fig, ax = plt.subplots(figsize=figsize)
    ax.scatter(x, y, color=BLUE, s=36, alpha=.85, label=_de(L, 'Beispielwerte', 'example values'))
    ax.plot(x, 2 + 0.8 * x, color=ORANGE, lw=2.5, label=_de(L, 'Modell', 'model'))
    ax.set_xlabel(_de(L, 'Eingabe $x$', 'input $x$'))
    ax.set_ylabel(_de(L, 'Ausgabe $y$', 'output $y$'))
    ax.legend(frameon=False, loc='upper left')
    fig.tight_layout()
