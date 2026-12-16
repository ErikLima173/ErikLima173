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


def gato(x: float, y: float, s: float = 1.0) -> str:
    """O mascote: o byte, um gatinho preto de moletom e olhos vermelhos, atrás do notebook."""
    PELO, CONTORNO, MOLETOM, INTERNO = "#0c0c0c", "#2e2e2e", "#1a1a1a", "#4a1218"

    def olho(cx: int) -> str:
        return (
            f'<ellipse class="eyeglow" cx="{cx}" cy="16" rx="16" ry="17" fill="{RED}" filter="url(#neon)"/>'
            f'<ellipse cx="{cx}" cy="16" rx="11" ry="13" fill="{RED}"/>'
            f'<ellipse cx="{cx}" cy="16" rx="2.6" ry="9.5" fill="#0a0a0a"/>'
            f'<circle cx="{cx + 3.5}" cy="10" r="3.3" fill="#fff"/>'
            f'<circle cx="{cx - 4}" cy="21" r="1.5" fill="#fff" opacity=".8"/>'
        )

    def patinha(cx: int) -> str:
        dedos = "".join(f'<circle cx="{cx + d}" cy="68" r="2.2" fill="{INTERNO}"/>' for d in (-6, 0, 6))
        return f'<ellipse cx="{cx}" cy="72" rx="16" ry="11" fill="{PELO}" stroke="{CONTORNO}" stroke-width="2"/>{dedos}'

    brasas = "".join(
        f'<rect class="ember" x="{bx}" y="0" width="{t}" height="{t}" fill="{RED}" '
        f'style="animation-duration:{dur}s;animation-delay:{d}s"/>'
        for bx, t, dur, d in ((-112, 3, 4.6, 0), (-97, 2, 5.2, 1.7), (-86, 3, 4.1, 3.1),
                              (86, 3, 4.8, .8), (99, 2, 5.4, 2.4), (111, 3, 4.3, 3.6))
    )
    caveira = (
        '<g transform="translate(-50 96)"><circle cy="-3" r="7.5" fill="#d6d6d6"/>'
        '<rect x="-4.5" y="1" width="9" height="6.5" rx="2" fill="#d6d6d6"/>'
        '<circle cx="-2.8" cy="-3.5" r="2" fill="#161616"/><circle cx="2.8" cy="-3.5" r="2" fill="#161616"/>'
        '<path d="M-2 4 V7.5 M0 4 V7.5 M2 4 V7.5" stroke="#161616" stroke-width=".9"/></g>'
    )
    rabo = "M70 118 C120 120 128 70 104 52"
    return f'''<g transform="translate({x} {y}) scale({s})">
  <g class="tail"><path d="{rabo}" stroke="{CONTORNO}" stroke-width="19" stroke-linecap="round" fill="none"/>
    <path d="{rabo}" stroke="{PELO}" stroke-width="14" stroke-linecap="round" fill="none"/></g>
  <ellipse cx="0" cy="128" rx="88" ry="66" fill="{MOLETOM}" stroke="{CONTORNO}" stroke-width="2"/>
  <path d="M-30 74 L-34 112 M30 74 L34 112" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>
  <circle cx="-34" cy="115" r="4" fill="{RED}"/><circle cx="34" cy="115" r="4" fill="{RED}"/>
  <ellipse cx="0" cy="20" rx="80" ry="72" fill="{MOLETOM}" stroke="{CONTORNO}" stroke-width="2"/>
  <ellipse cx="0" cy="24" rx="66" ry="56" fill="#050505"/>
  <g class="ear-l"><path d="M-52 -14 L-46 -66 L-12 -34Z" fill="{PELO}" stroke="{CONTORNO}" stroke-width="2" stroke-linejoin="round"/><path d="M-44 -22 L-42 -52 L-22 -34Z" fill="{INTERNO}"/></g>
  <g class="ear-r"><path d="M52 -14 L46 -66 L12 -34Z" fill="{PELO}" stroke="{CONTORNO}" stroke-width="2" stroke-linejoin="round"/><path d="M44 -22 L42 -52 L22 -34Z" fill="{INTERNO}"/></g>
  <ellipse cx="0" cy="22" rx="58" ry="48" fill="{PELO}" stroke="#1e1e1e" stroke-width="1.5"/>
  <path d="M-52 44 A58 48 0 0 0 52 44" stroke="{RED}" stroke-width="2" fill="none" opacity=".45"/>
  <g class="eyes">{olho(-22)}{olho(22)}</g>
  <path d="M-4 28 L4 28 L0 33Z" fill="#8f1d27"/>
  <path d="M-8 37 Q-4 42 0 37 Q4 42 8 37" stroke="#6a6a6a" stroke-width="2" fill="none" stroke-linecap="round"/>
  <path d="M2.6 39.4 L4.7 45 L6.8 39.2Z" fill="#ededed"/>
  <path d="M-64 30 L-86 26 M-64 37 L-86 40 M64 30 L86 26 M64 37 L86 40" stroke="#3a3a3a" stroke-width="1.5" stroke-linecap="round"/>
  <ellipse class="glow" cx="0" cy="62" rx="60" ry="18" fill="{RED}"/>
  <rect x="-78" y="70" width="156" height="98" rx="8" fill="#161616" stroke="{CONTORNO}" stroke-width="2"/>
  <g transform="translate(0 112)"><path d="M0 -16 L18 -10 L18 4 C18 14 9 20 0 24 C-9 20 -18 14 -18 4 L-18 -10Z" fill="none" stroke="{RED}" stroke-width="3"/>
    <path d="M-7 3 L-2 8 L8 -4" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>
  {caveira}
  <text x="38" y="152" font-size="11" fill="#555" text-anchor="middle">=^.^=</text>
  {patinha(-60)}{patinha(60)}
  <g transform="translate(0 70)">{brasas}</g>
</g>'''


def banner():
    import random
    rnd = random.Random(173)
    W, H = 1200, 320
    chars = "01アイウエオカキクケコサシスセソタチツテトナニヌネノ0123456789ABCDEF"
    n, lh = 20, 18
    period = n * lh
    rain = []
    for col in range(0, W, 22):
        seq = [rnd.choice(chars) for _ in range(n)]
        spans = "".join(f'<tspan x="{col}" dy="{lh}">{c}</tspan>' for c in seq + seq)
        dur = rnd.uniform(7, 16)
        op = rnd.choice((.10, .16, .22, .3))
        rain.append(f'<text class="rain" y="{-period}" opacity="{op}" '
                    f'style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.uniform(0, dur):.1f}s">{spans}</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="erik lima, ethical hacker em formação, com o mascote byte, um gatinho preto de moletom e olhos vermelhos">
<defs>
  <radialGradient id="glow" cx=".22" cy=".5" r=".6"><stop offset="0" stop-color="{RED}" stop-opacity=".16"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".55" stop-color="#fff" stop-opacity=".15"/><stop offset=".75" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity=".9"/>
  </linearGradient>
  <mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".35"/></pattern>
  <clipPath id="r"><rect width="{W}" height="{H}" rx="10"/></clipPath>
  <filter id="neon" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="4"/></filter>
  <mask id="crescente"><circle r="15" fill="#fff"/><circle cx="7" cy="-5" r="13" fill="#000"/></mask>
  <style>
    text {{ font-family: {FONT}; }}
    .rain {{ fill: {RED}; font-size: 15px; animation-name: fall; animation-timing-function: linear; animation-iteration-count: infinite; }}
    @keyframes fall {{ to {{ transform: translateY({period}px) }} }}
    .cur {{ animation: blink 1.1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0 }} }}
    .g1, .g2 {{ opacity: 0; animation: glitch 4.5s steps(1) infinite; }}
    .g2 {{ animation-delay: .07s; }}
    @keyframes glitch {{
      0%, 86%, 100% {{ opacity: 0; transform: none; }}
      87% {{ opacity: .9; transform: translate(-5px, 2px); }}
      89% {{ opacity: .9; transform: translate(4px, -2px); }}
      91% {{ opacity: .9; transform: translate(-2px, 0); }}
      93% {{ opacity: 0; transform: none; }}
      95% {{ opacity: .8; transform: translate(6px, 1px); }}
      96% {{ opacity: 0; }}
    }}
    .shake {{ animation: shake 4.5s steps(1) infinite; }}
    @keyframes shake {{ 0%, 86%, 100% {{ transform: none }} 88% {{ transform: translate(2px, 0) }} 90% {{ transform: translate(-2px, 0) }} 92% {{ transform: none }} }}
    .line {{ animation: grow 1.2s ease-out .3s both; transform-box: fill-box; transform-origin: left; }}
    @keyframes grow {{ from {{ transform: scaleX(0) }} to {{ transform: scaleX(1) }} }}
    .eyes {{ animation: piscar 5s infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes piscar {{ 0%, 92%, 100% {{ transform: scaleY(1) }} 95% {{ transform: scaleY(.1) }} }}
    .tail {{ animation: rabo 2.6s ease-in-out infinite alternate; transform-origin: 70px 118px; }}
    @keyframes rabo {{ from {{ transform: rotate(-8deg) }} to {{ transform: rotate(10deg) }} }}
    .ear-r {{ animation: orelha 6s infinite; transform-origin: 30px -24px; }}
    @keyframes orelha {{ 0%, 80%, 86%, 100% {{ transform: none }} 83% {{ transform: rotate(14deg) }} }}
    .glow {{ opacity: .1; animation: luz 2.2s ease-in-out infinite alternate; }}
    @keyframes luz {{ to {{ opacity: .22 }} }}
    .eyeglow {{ opacity: .45; animation: pulsar 3s ease-in-out infinite alternate; }}
    @keyframes pulsar {{ to {{ opacity: .85 }} }}
    .ember {{ opacity: 0; animation-name: brasa; animation-timing-function: ease-out; animation-iteration-count: infinite; }}
    @keyframes brasa {{ 0% {{ opacity: 0; transform: translate(0, 0) }} 12% {{ opacity: .9 }} 70% {{ opacity: .5 }} 100% {{ opacity: 0; transform: translate(8px, -150px) }} }}
    .tag {{ fill: none; stroke: #3a1418; }}
  </style>
</defs>
<g clip-path="url(#r)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <g mask="url(#m)">{"".join(rain)}</g>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  <text x="64" y="70" font-size="16" fill="{DGREY}"><tspan fill="{RED}">erik</tspan>@jarinu:~$ ./apresentar --fofo --sombrio</text>
  <g class="shake">
    <text class="g1" x="60" y="150" font-size="74" font-weight="700" fill="{RED}">ERIK LIMA</text>
    <text class="g2" x="60" y="150" font-size="74" font-weight="700" fill="#3ad7ff">ERIK LIMA</text>
    <text x="60" y="150" font-size="74" font-weight="700" fill="{WHITE}">ERIK LIMA</text>
  </g>
  <rect class="cur" x="472" y="98" width="32" height="56" fill="{RED}"/>
  <rect class="line" x="64" y="174" width="150" height="3" fill="{RED}"/>
  <text x="64" y="212" font-size="21" fill="{WHITE}">ethical hacker <tspan fill="{RED}">em formação</tspan></text>
  <text x="64" y="240" font-size="16" fill="{GREY}">dev web <tspan fill="{RED}">→</tspan> blue team / SOC  ·  jarinu/sp, brasil</text>
  {"".join(f'<rect class="tag" x="{x}" y="258" width="{w}" height="26" rx="13"/><text x="{x + w / 2}" y="276" font-size="13" fill="{GREY}" text-anchor="middle">{t}</text>' for x, w, t in ((64, 110, "#blueteam"), (184, 80, "#soc"), (274, 92, "#linux"), (376, 132, "#logs &amp; siem"), (518, 120, "#mitre-att&amp;ck")))}
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
  <g transform="translate(1132 54)"><circle r="28" fill="{RED}" opacity=".12" filter="url(#neon)"/><circle r="15" fill="#d9d9d9" mask="url(#crescente)"/></g>
  {gato(990, 120, 1.0)}
  <text x="1170" y="311" font-size="11" fill="{DGREY}" text-anchor="end">byte · vigia noturno dos logs 🌙</text>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="10" fill="none" stroke="{BORDER}"/>
</svg>
'''
    (OUT / "banner.svg").write_text(svg, encoding="utf-8")


def terminal():
    P = f'<tspan fill="{RED}">erik</tspan><tspan fill="{DGREY}">@jarinu:~$ </tspan>'
    lines = [
        ("cmd", "whoami"),
        ("out", [("erik · dev web (JS/TS, Node, Supabase) estudando segurança defensiva", WHITE)]),
        ("cmd", "cat estudando.txt"),
        ("out", [("- ", RED), ("redes: TCP/IP, DNS, HTTP", WHITE), ("   - ", RED), ("linux e linha de comando", WHITE)]),
        ("out", [("- ", RED), ("análise de logs", WHITE), ("            - ", RED), ("MITRE ATT&CK", WHITE)]),
        ("cmd", "log-hunter amostras/auth.log"),
        ("out", [(" CRÍTICO ", "#ffffff", RED), (" login aceito depois de várias falhas ", WHITE), ("[T1110, T1078]", DGREY)]),
        ("out", [(" ALTO    ", "#ff5c5c"), (" força bruta em SSH ", WHITE), ("[T1110.001]", DGREY)]),
        ("cmd", "cat objetivo.txt"),
        ("out", [("trabalhar em um SOC, no blue team.", WHITE)]),
        ("cmd", "cat byte.txt"),
        ("out", [(" /\\_/\\  ", WHITE), ("byte, gato preto de plantão", GREY)]),
        ("out", [("( ", WHITE), ("o", RED), (".", WHITE), ("o", RED), (" ) ", WHITE), ("vigia os logs de madrugada", GREY)]),
        ("out", [(" > ^ <  ", WHITE), ("e não deixa nada passar", GREY)]),
    ]
    TW, LH, TOP = 800, 27, 60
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
            spans, bg, x = [], [], 0
            for parte in content:
                txt, c = parte[0], parte[1]
                if len(parte) == 3:
                    bg.append(f'<rect x="{24 + x * 9.6:.1f}" y="{y - 15}" width="{len(txt) * 9.6:.1f}" height="21" fill="{parte[2]}"/>')
                spans.append(f'<tspan fill="{c}">{esc(txt)}</tspan>')
                x += len(txt)
            rows.append(f'<g class="ln" style="animation-delay:{t}s">{"".join(bg)}<text x="24" y="{y}">{"".join(spans)}</text></g>')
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
