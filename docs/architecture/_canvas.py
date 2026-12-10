"""Shared SVG canvas helpers (copied from pepe-voice-calls render-evals-diagrams.py)."""
from pathlib import Path
from html import escape
import shutil
import xml.etree.ElementTree as ET
import subprocess
CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

OUT = Path(__file__).resolve().parent
WS_DOCS = Path('/Users/pablo/.openclaw/workspace/docs')
BLUE = '#2563EB'; PURPLE = '#9333EA'; GREEN = '#16A34A'; SLATE = '#475569'; ORANGE = '#EA580C'; AMBER = '#CA8A04'; RED = '#DC2626'; INK = '#172033'
TINT = {BLUE: '#E0F2FE', PURPLE: '#F3E8FF', GREEN: '#DCFCE7', SLATE: '#EEF2FF', ORANGE: '#FFF1E8', AMBER: '#FEF3C7', RED: '#FEE2E2'}
ICONS = {
 'phone': 'M5 3h4l2 5-3 2a16 16 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2C9 20 4 15 3 5a2 2 0 0 1 2-2Z',
 'monitor': 'M3 4h18v13H3ZM8 21h8M12 17v4',
 'cloud': 'M6 18a4 4 0 1 1 0-8 6 6 0 0 1 12-2 5 5 0 0 1 0 10Z',
 'shield': 'M12 2 3 6v6c0 5 9 10 9 10s9-5 9-10V6ZM8 12l3 3 5-6',
 'file': 'M5 2h9l5 5v15H5ZM14 2v6h5M8 12h8M8 16h8',
 'gear': 'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8ZM12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2',
 'db': 'M3 5c0-4 18-4 18 0s-18 4-18 0Zm0 0v14c0 4 18 4 18 0V5M3 12c0 4 18 4 18 0',
 'chat': 'M3 3h18v14H9l-6 5ZM7 7h10M7 11h7',
 'person': 'M12 3a4 4 0 1 0 0 8 4 4 0 0 0 0-8ZM4 22v-3a8 8 0 0 1 16 0v3',
 'check': 'M4 12l5 5L20 6',
 'flask': 'M9 2h6M10 2v7L4 20a1 1 0 0 0 1 2h14a1 1 0 0 0 1-2L14 9V2M7 15h10',
 'repeat': 'M17 2l4 4-4 4M3 11V9a3 3 0 0 1 3-3h15M7 22l-4-4 4-4M21 13v2a3 3 0 0 1-3 3H3',
 'scale': 'M12 3v18M5 21h14M3 8l4 8H-1ZM21 8l4 8h-8ZM3 8h18',
 'gate': 'M4 21V7l8-4 8 4v14M9 21v-6h6v6',
 'clock': 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18ZM12 7v5l3 3',
 'queue': 'M3 5h18M3 12h18M3 19h18M7 3v4M12 10v4M17 17v4',
 'key': 'M14 7a5 5 0 1 1-4 8L3 22H1v-4l7-7a5 5 0 0 1 6-4ZM16 7h.01',
 'box': 'M3 7l9-4 9 4v10l-9 4-9-4ZM3 7l9 4 9-4M12 11v10',
 'users': 'M9 3a4 4 0 1 0 0 8 4 4 0 0 0 0-8ZM2 21v-2a7 7 0 0 1 14 0v2M16 3.5a4 4 0 0 1 0 7M18 14a7 7 0 0 1 4 6v1',
 'bot': 'M5 8h14v11H5ZM12 4v4M9 13h.01M15 13h.01M9 16h6M2 12v3M22 12v3',
 'globe': 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18ZM3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18',
 'chart': 'M3 3v18h18M7 15l4-4 3 3 6-6',
}


class Canvas:
    def __init__(self, w, h):
        self.w, self.h, self.s = w, h, []
        self.s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Arial, sans-serif"><defs>')
        for c in [BLUE, PURPLE, GREEN, SLATE, ORANGE, RED, AMBER]:
            self.s.append(f'<marker id="m{c[1:]}" markerWidth="9" markerHeight="9" refX="8" refY="4" orient="auto-start-reverse"><path d="M0 0 L8 4 L0 8Z" fill="{c}"/></marker>')
        self.s.append('</defs>')
        self.rect(0, 0, w, h, '#F8FAFC', r=0)

    def txt(self, x, y, t, size=24, weight=400, fill=INK, anchor='start'):
        self.s.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(t)}</text>')

    def rect(self, x, y, w, h, fill, stroke='none', r=18, sw=2, dash=False):
        d = ' stroke-dasharray="10 8"' if dash else ''
        self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def icon(self, x, y, kind, color, bg='#FFFFFF', size=44):
        self.rect(x, y, size, size, bg, r=12)
        self.s.append(f'<g transform="translate({x+9},{y+9}) scale({(size-18)/24})" fill="none" stroke="{color}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="{ICONS[kind]}"/></g>')

    def group(self, x, y, w, h, title, kind, color, sub=None, dash=False):
        self.rect(x, y, w, h, TINT[color], color, r=24, dash=dash)
        self.icon(x + 22, y + 20, kind, color)
        self.txt(x + 80, y + 50, title, 28, 700)
        if sub: self.txt(x + 80, y + 80, sub, 21, fill=SLATE)

    def card(self, x, y, w, h, title, lines, kind, color, tag=None, size=24):
        self.rect(x, y, w, h, '#FFFFFF', color, r=16, sw=1.5)
        self.s.append(f'<path d="M{x+2} {y+22}V{y+h-22}" stroke="{color}" stroke-width="5" stroke-linecap="round"/>')
        self.icon(x + 20, y + 18, kind, color, TINT[color])
        self.txt(x + 78, y + 48, title, 25, 700)
        for i, line in enumerate(lines): self.txt(x + 22, y + 92 + i * 31, line, size, fill=SLATE)
        if tag:
            tw = len(tag) * 11 + 26
            self.rect(x + 22, y + h - 42, tw, 28, TINT[color], r=8)
            self.txt(x + 35, y + h - 22, tag, 17, 600, fill=color)

    def cyl(self, x, y, w, h, title, sub, color):
        ry = 14
        self.s.append(f'<path d="M{x},{y+ry} A{w/2},{ry} 0 0 1 {x+w},{y+ry} L{x+w},{y+h-ry} A{w/2},{ry} 0 0 1 {x},{y+h-ry} Z" fill="{TINT[color]}" stroke="{color}" stroke-width="2"/>')
        self.s.append(f'<ellipse cx="{x+w/2}" cy="{y+ry}" rx="{w/2}" ry="{ry}" fill="#FFFFFF" stroke="{color}" stroke-width="2"/>')
        self.txt(x + w / 2, y + h / 2 + 8, title, 23, 700, anchor='middle')
        self.txt(x + w / 2, y + h / 2 + 36, sub, 19, fill=SLATE, anchor='middle')

    def edge(self, d, color, label=None, x=0, y=0, dash=False, both=False, num=None, nx=None, ny=None, w=5):
        m = f'url(#m{color[1:]})'
        self.s.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" marker-end="{m}"' + (f' marker-start="{m}"' if both else '') + (' stroke-dasharray="10 8"' if dash else '') + '/>')
        if label:
            lw = len(label) * 11 + 24
            self.rect(x - lw / 2, y - 24, lw, 33, '#FFFFFF', color, r=8, sw=1)
            self.txt(x, y, label, 20, 600, color, 'middle')
        if num is not None: self.badge(nx if nx is not None else x, ny if ny is not None else y, num, color)

    def badge(self, x, y, n, color):
        self.s.append(f'<circle cx="{x}" cy="{y}" r="18" fill="{color}" stroke="#FFFFFF" stroke-width="3"/>')
        self.txt(x, y + 7, str(n), 20, 700, '#FFFFFF', 'middle')

    def save(self, name, title):
        svg = ''.join(self.s) + '</svg>'
        ET.fromstring(svg)
        (OUT / f'{name}.svg').write_text(svg)
        (OUT / f'{name}.html').write_text(f'<!doctype html><meta charset="utf-8"><title>{escape(title)}</title><style>body{{margin:0;background:#F8FAFC}}svg{{width:100%;height:auto}}</style>' + svg)
        png = OUT / f'{name}.png'
        subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={self.w},{self.h}',f'--screenshot={png}',(OUT/f'{name}.svg').as_uri()],check=True,capture_output=True,timeout=120)
        shutil.copy2(png, WS_DOCS / png.name)
        print(png)
