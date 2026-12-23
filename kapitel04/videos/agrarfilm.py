# -*- coding: utf-8 -*-
"""Gemeinsame Grundlage der Manim-Filme (in allen videos-Ordnern identisch): Farben, Text, Mulcher, bauen()."""
import os, shutil, subprocess, sys
from pathlib import Path
from manim import *

L = os.environ.get('FILM_LANG', 'de')
T = lambda de, en: de if L == 'de' else en
config.pixel_width, config.pixel_height, config.frame_rate = 1280, 640, 30
config.frame_height = 7.0; config.frame_width = 14.0
config.background_color = '#FFFFFF'
INK, HOCH, KURZ, BODEN = '#222222', '#3F8F46', '#C6E0B4', '#EFE6DA'
PH = ['#2F6FDF', '#1f9d6b', '#E67E22', '#8E44AD', '#D62728']
FONT = 'Liberation Sans' if 'Liberation Sans' in Text.font_list() else 'Arial'


def txt(s, size=30, color=INK, bold=False):
    return Text(s, font=FONT, font_size=size, color=color, weight=BOLD if bold else NORMAL)


def mulcher(s=1.0):
    k = RoundedRectangle(width=.95, height=.62, corner_radius=.1, color='#1d4fa8', fill_color='#2F6FDF', fill_opacity=1, stroke_width=2)
    r = VGroup(*[Rectangle(width=.3, height=.13, color='#222', fill_color='#222', fill_opacity=1, stroke_width=0).move_to([a, b, 0]) for a in (-.28, .28) for b in (-.36, .36)])
    m = Rectangle(width=.36, height=.78, color='#b35c0c', fill_color='#E67E22', fill_opacity=1, stroke_width=2).move_to([-.72, 0, 0])
    p = Triangle(color=WHITE, fill_color=WHITE, fill_opacity=1, stroke_width=0).scale(.12).rotate(-PI / 2).move_to([.25, 0, 0])
    return VGroup(m, r, k, p).scale(s)


def streifen(x0, x1, y, n, h=.8):
    b = (x1 - x0) / n
    return VGroup(*[Rectangle(width=b * 1.04, height=h, stroke_width=0, fill_color=HOCH, fill_opacity=1).move_to([x0 + (i + .5) * b, y, 0]) for i in range(n)])


def baeume(x0, x1, y, n):
    return VGroup(*[VGroup(Circle(radius=.36, color='#6FAE6D', fill_color='#8CC28A', fill_opacity=1, stroke_width=1), Dot(radius=.08, color='#8A6A4A')).move_to([x, y, 0]) for x in np.linspace(x0, x1, n)])


def bauen(datei, szenen):
    """szenen = [(Klassenname, Dateiname), …]; erzeugt je Sprache mp4 und Standbild jpg neben der Datei."""
    hier = Path(datei).resolve().parent; tmp = hier / '_tmp'
    for lang in ('de', 'en'):
        for szene, name in szenen:
            subprocess.run([sys.executable, '-m', 'manim', 'render', '--media_dir', str(tmp), '-o', f'{name}.{lang}', str(Path(datei).resolve()), szene], env={**os.environ, 'FILM_LANG': lang}, check=True)
            quelle = next(tmp.rglob(f'{name}.{lang}.mp4')); ziel = hier / f'{name}.{lang}.mp4'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(quelle), '-c:v', 'libx264', '-crf', '24', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', str(ziel)], check=True)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-sseof', '-0.2', '-i', str(ziel), '-frames:v', '1', '-q:v', '3', str(ziel.with_suffix('.jpg'))], check=True)
            print('Film:', ziel.name)
    shutil.rmtree(tmp)
