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
    """O mascote: o byte, um gatinho de moletom preto atrás do notebook."""
    CREME, ROSA, OLHO = "#f3ece6", "#f4a7b0", "#1a1a1a"
    coracao = "M0 3 C0 -1 -6 -1 -6 3 C-6 6 0 9 0 11 C0 9 6 6 6 3 C6 -1 0 -1 0 3Z"
    coracoes = "".join(
        f'<path class="heart" d="{coracao}" fill="{RED}" transform="translate({dx} 0)" '
        f'style="animation-delay:{d}s"/>' for dx, d in ((-104, 0), (100, 1.4), (-92, 2.8))
    )
    return f'''<g transform="translate({x} {y}) scale({s})">
  <g class="tail"><path d="M70 118 C120 120 128 70 104 52" stroke="{CREME}" stroke-width="15" stroke-linecap="round" fill="none"/></g>
  <ellipse cx="0" cy="128" rx="88" ry="66" fill="#151515" stroke="#262626" stroke-width="2"/>
  <path d="M-30 74 L-34 112 M30 74 L34 112" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>
  <circle cx="-34" cy="115" r="4" fill="{RED}"/><circle cx="34" cy="115" r="4" fill="{RED}"/>
  <ellipse cx="0" cy="20" rx="80" ry="72" fill="#151515" stroke="#262626" stroke-width="2"/>
  <g class="ear-l"><path d="M-52 -14 L-46 -66 L-12 -34Z" fill="{CREME}"/><path d="M-44 -22 L-42 -52 L-22 -34Z" fill="{ROSA}"/></g>
  <g class="ear-r"><path d="M52 -14 L46 -66 L12 -34Z" fill="{CREME}"/><path d="M44 -22 L42 -52 L22 -34Z" fill="{ROSA}"/></g>
  <ellipse cx="0" cy="22" rx="58" ry="48" fill="{CREME}"/>
  <g class="eyes"><ellipse cx="-22" cy="16" rx="9" ry="11" fill="{OLHO}"/><ellipse cx="22" cy="16" rx="9" ry="11" fill="{OLHO}"/>
    <circle cx="-19" cy="11" r="3.4" fill="#fff"/><circle cx="25" cy="11" r="3.4" fill="#fff"/></g>
  <ellipse cx="-38" cy="34" rx="9" ry="5.5" fill="{ROSA}" opacity=".7"/><ellipse cx="38" cy="34" rx="9" ry="5.5" fill="{ROSA}" opacity=".7"/>
  <path d="M-4 28 L4 28 L0 33Z" fill="{ROSA}"/>
  <path d="M-8 37 Q-4 42 0 37 Q4 42 8 37" stroke="{OLHO}" stroke-width="2" fill="none" stroke-linecap="round"/>
  <path d="M-64 30 L-86 26 M-64 37 L-86 40 M64 30 L86 26 M64 37 L86 40" stroke="#5a5a5a" stroke-width="1.5" stroke-linecap="round"/>
  <ellipse class="glow" cx="0" cy="62" rx="60" ry="18" fill="{RED}"/>
  <rect x="-78" y="70" width="156" height="98" rx="8" fill="#1d1d1d" stroke="#333" stroke-width="2"/>
  <g transform="translate(0 112)"><path d="M0 -16 L18 -10 L18 4 C18 14 9 20 0 24 C-9 20 -18 14 -18 4 L-18 -10Z" fill="none" stroke="{RED}" stroke-width="3"/>
    <path d="M-7 3 L-2 8 L8 -4" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>
  <path d="M-52 92 C-52 87 -58 87 -58 92 C-58 95 -52 98 -52 100 C-52 98 -46 95 -46 92 C-46 87 -52 87 -52 92Z" fill="{ROSA}"/>
  <text x="38" y="152" font-size="11" fill="#555" text-anchor="middle">=^.^=</text>
  <ellipse cx="-60" cy="72" rx="16" ry="11" fill="{CREME}"/><ellipse cx="60" cy="72" rx="16" ry="11" fill="{CREME}"/>
  <g transform="translate(0 46)">{coracoes}</g>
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
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="erik lima, ethical hacker em formação, com o mascote byte, um gatinho de moletom">
<defs>
  <radialGradient id="glow" cx=".22" cy=".5" r=".6"><stop offset="0" stop-color="{RED}" stop-opacity=".16"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".55" stop-color="#fff" stop-opacity=".15"/><stop offset=".75" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity=".9"/>
  </linearGradient>
  <mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".35"/></pattern>
  <clipPath id="r"><rect width="{W}" height="{H}" rx="10"/></clipPath>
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
    .glow {{ opacity: .08; animation: brilho 2.2s ease-in-out infinite alternate; }}
    @keyframes brilho {{ to {{ opacity: .14 }} }}
    .heart {{ opacity: 0; animation: sobe 4.2s ease-out infinite; transform-box: fill-box; }}
    @keyframes sobe {{ 0% {{ opacity: 0; translate: 0 0; scale: .6 }} 15% {{ opacity: .95 }} 100% {{ opacity: 0; translate: 0 -120px; scale: 1.1 }} }}
    .tag {{ fill: none; stroke: #3a1418; }}
  </style>
</defs>
<g clip-path="url(#r)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <g mask="url(#m)">{"".join(rain)}</g>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  <text x="64" y="70" font-size="16" fill="{DGREY}"><tspan fill="{RED}">erik</tspan>@jarinu:~$ ./apresentar --modo fofo</text>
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
  {gato(990, 120, 1.0)}
  <text x="1170" y="311" font-size="11" fill="{DGREY}" text-anchor="end">byte, gerente de segurança 🐾</text>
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
        ("out", [(" /\\_/\\  ", "#f3ece6"), ("byte, gato de plantão", GREY)]),
        ("out", [("( o.o ) ", "#f3ece6"), ("vigia os logs e pede", GREY)]),
        ("out", [(" > ♥ <  ", RED), ("carinho a cada alerta", GREY)]),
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
