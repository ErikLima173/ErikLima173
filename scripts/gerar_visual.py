"""Gera os SVGs do perfil: banner e terminal.

Uso: python scripts/gerar_visual.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

BG, PANEL, BORDER = "#0a0a0a", "#0d0d0d", "#222222"
RED, WHITE, GREY, DGREY = "#e63946", "#e6e6e6", "#8a8a8a", "#4a4a4a"
FONT = "'Fira Code','JetBrains Mono','Cascadia Code',Consolas,'Courier New',monospace"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def banner():
    import random
    rnd = random.Random(173)
    W, H = 1200, 260
    rows = [" ".join(f"{rnd.randrange(256):02x}" for _ in range(24)) for _ in range(8)]
    # 8 linhas únicas repetidas: o deslocamento de 8 linhas fecha o loop sem salto
    hexdump = "".join(f'<text x="640" y="{24 + i * 20}">{rows[i % 8]}</text>' for i in range(22))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="erik lima — dev web estudando segurança defensiva">
<defs>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#1c1c1c"/></pattern>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity=".25"/>
  </linearGradient>
  <mask id="m"><rect x="600" y="0" width="{W - 600}" height="{H}" fill="url(#fade)"/></mask>
  <clipPath id="r"><rect width="{W}" height="{H}" rx="8"/></clipPath>
  <style>
    text {{ font-family: {FONT}; }}
    .cur {{ animation: blink 1.1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0 }} }}
    .hex {{ animation: up 24s linear infinite; }}
    @keyframes up {{ to {{ transform: translateY(-160px) }} }}
    .line {{ animation: grow 1.2s ease-out .3s both; transform-box: fill-box; transform-origin: left; }}
    @keyframes grow {{ from {{ transform: scaleX(0) }} to {{ transform: scaleX(1) }} }}
  </style>
</defs>
<g clip-path="url(#r)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="{H}" fill="url(#dots)"/>
  <g mask="url(#m)"><g class="hex" fill="#3a1418" font-size="14">{hexdump}</g></g>
  <text x="64" y="72" font-size="16" fill="{DGREY}">~/erik-lima</text>
  <text x="60" y="142" font-size="66" font-weight="700" fill="{WHITE}">erik lima</text>
  <rect class="cur" x="424" y="96" width="30" height="52" fill="{RED}"/>
  <rect class="line" x="64" y="164" width="120" height="2" fill="{RED}"/>
  <text x="64" y="198" font-size="19" fill="{GREY}">dev web <tspan fill="{RED}">→</tspan> segurança defensiva</text>
  <text x="64" y="226" font-size="14" fill="{DGREY}">jarinu/sp · brasil   ·   foco: blue team / SOC</text>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="8" fill="none" stroke="{BORDER}"/>
</svg>
'''
    (OUT / "banner.svg").write_text(svg, encoding="utf-8")


def terminal():
    P = f'<tspan fill="{RED}">erik</tspan><tspan fill="{DGREY}">@jarinu:~$ </tspan>'
    lines = [
        ("cmd", "whoami"),
        ("out", [("dev web (JS/TS, Node, Supabase) estudando segurança defensiva", WHITE)]),
        ("cmd", "cat estudando.txt"),
        ("out", [("- ", RED), ("redes: TCP/IP, DNS, HTTP", WHITE)]),
        ("out", [("- ", RED), ("linux e linha de comando", WHITE)]),
        ("out", [("- ", RED), ("análise de logs", WHITE)]),
        ("cmd", "cat objetivo.txt"),
        ("out", [("trabalhar em um SOC, no blue team.", WHITE)]),
    ]
    TW, LH, TOP = 760, 28, 60
    TH = TOP + LH * (len(lines) + 1) + 4
    rows, t = [], 0.3
    for i, (kind, content) in enumerate(lines):
        y = TOP + i * LH
        if kind == "cmd":
            n = len(content)
            dur = round(0.05 * n + 0.2, 2)
            rows.append(
                f'<g class="ln" style="animation-delay:{t}s"><text x="24" y="{y}">{P}</text>'
                f'<text x="184" y="{y}" fill="{WHITE}">{esc(content)}</text>'
                f'<rect class="type" x="182" y="{y - 20}" width="{n * 10 + 30}" height="27" fill="{PANEL}" '
                f'style="animation-delay:{t + 0.2}s;animation-duration:{dur}s;animation-timing-function:steps({n})"/></g>'
            )
            t += dur + 0.45
        else:
            spans = "".join(f'<tspan fill="{c}">{esc(txt)}</tspan>' for txt, c in content)
            rows.append(f'<g class="ln" style="animation-delay:{t}s"><text x="24" y="{y}">{spans}</text></g>')
            t += 0.2
    yc = TOP + len(lines) * LH
    rows.append(f'<g class="ln" style="animation-delay:{t}s"><text x="24" y="{yc}">{P}<tspan class="cur" fill="{RED}">█</tspan></text></g>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TH}" viewBox="0 0 {TW} {TH}" role="img" aria-label="Terminal: quem é o Erik e o que está estudando">
<style>
  text {{ font-family: {FONT}; font-size: 16px; white-space: pre; }}
  .ln {{ opacity: 0; animation: show .01s linear forwards; }}
  @keyframes show {{ to {{ opacity: 1 }} }}
  .type {{ animation-name: type; animation-fill-mode: forwards; transform-box: fill-box; transform-origin: right; }}
  @keyframes type {{ to {{ transform: scaleX(0) }} }}
  .cur {{ animation: blink 1.1s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0 }} }}
</style>
<rect x=".5" y=".5" width="{TW - 1}" height="{TH - 1}" rx="8" fill="{PANEL}" stroke="{BORDER}"/>
<line x1="1" x2="{TW - 1}" y1="30" y2="30" stroke="{BORDER}"/>
<circle cx="20" cy="15" r="5" fill="{DGREY}"/><circle cx="36" cy="15" r="5" fill="{DGREY}"/><circle cx="52" cy="15" r="5" fill="{DGREY}"/>
{''.join(rows)}
</svg>
'''
    (OUT / "terminal.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    banner()
    terminal()
    print("ok")
