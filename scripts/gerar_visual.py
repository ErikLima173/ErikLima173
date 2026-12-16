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
    W, H = 1200, 220
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="erik lima — dev web estudando segurança defensiva">
<style>
  text {{ font-family: {FONT}; }}
  .cur {{ animation: blink 1.1s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0 }} }}
</style>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="8" fill="{BG}" stroke="{BORDER}"/>
<text x="64" y="70" font-size="16" fill="{DGREY}">~/erik-lima</text>
<text x="60" y="140" font-size="64" font-weight="700" fill="{WHITE}">erik lima</text>
<rect class="cur" x="420" y="96" width="30" height="50" fill="{RED}"/>
<text x="64" y="180" font-size="18" fill="{GREY}">dev web <tspan fill="{RED}">→</tspan> segurança defensiva</text>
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
