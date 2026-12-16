"""Gera os SVGs estáticos do perfil: banner, terminal, painel SOC e rodapé.

Uso: python scripts/gerar_visual.py
"""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)
rnd = random.Random(1337)

BG, PANEL, BORDER = "#050505", "#0b0b0b", "#1f1f1f"
RED, DRED, DIM = "#ff2a2a", "#8b0000", "#2a0505"
WHITE, GREY, DGREY = "#e8e8e8", "#7a7a7a", "#3d3d3d"
AMBER, CYAN = "#ffb000", "#00e5ff"
FONT = "'Fira Code','JetBrains Mono','Cascadia Code',Consolas,'Courier New',monospace"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


SCANLINES = f'''<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="2" fill="#000" opacity=".35"/></pattern>'''


# =================================================================== banner
def banner():
    W, H = 1200, 340
    base = [
        f"0x{rnd.randrange(0x10000000, 0xffffffff):08x}  " + " ".join(f"{rnd.randrange(256):02x}" for _ in range(52))
        for _ in range(10)
    ]
    # 10 linhas únicas repetidas: o deslocamento de 160px (10 linhas) fecha o loop sem salto
    hexdump = [f'<text x="10" y="{18 + r * 16}">{base[r % 10]}</text>' for r in range(32)]

    corners = []
    for (x, y, dx, dy) in [(24, 24, 1, 1), (W - 24, 24, -1, 1), (24, H - 24, 1, -1), (W - 24, H - 24, -1, -1)]:
        corners.append(f'<path d="M{x},{y + 28 * dy} V{y} H{x + 28 * dx}" fill="none" stroke="{RED}" stroke-width="2"/>')

    name = "erik lima"
    title_attrs = f'x="600" y="178" text-anchor="middle" font-size="104" font-weight="700" letter-spacing="2"'
    slices = []
    for i, (y, h, d) in enumerate([(100, 22, "0s"), (132, 14, "1.7s"), (152, 30, "3.1s")]):
        slices.append(
            f'<clipPath id="sl{i}"><rect x="0" y="{y}" width="{W}" height="{h}"/></clipPath>'
            f'<g clip-path="url(#sl{i})"><g class="slice" style="animation-delay:{d}">'
            f'<text {title_attrs} fill="{WHITE}">{name}</text></g></g>'
        )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="erik lima - analista SOC">
<defs>
  {SCANLINES}
  <radialGradient id="vig" cx=".5" cy=".5" r=".75">
    <stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".95"/>
  </radialGradient>
  <radialGradient id="redglow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{RED}" stop-opacity=".18"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="round"><rect width="{W}" height="{H}" rx="12"/></clipPath>
  <style>
    text {{ font-family: {FONT}; }}
    .hex {{ animation: drift 40s linear infinite; }}
    @keyframes drift {{ from {{ transform: translateY(0) }} to {{ transform: translateY(-160px) }} }}
    .crt {{ animation: flicker 5s infinite; }}
    @keyframes flicker {{ 0%,100% {{ opacity: 1 }} 41% {{ opacity: 1 }} 42% {{ opacity: .82 }} 43% {{ opacity: 1 }} 77% {{ opacity: 1 }} 78% {{ opacity: .9 }} 79% {{ opacity: 1 }} }}
    .gr {{ animation: gr 3.2s steps(1) infinite; }}
    @keyframes gr {{ 0%,88% {{ transform: translate(-3px,0) }} 89% {{ transform: translate(-12px,2px) }} 92% {{ transform: translate(7px,-1px) }} 95%,100% {{ transform: translate(-3px,0) }} }}
    .gc {{ animation: gc 3.2s steps(1) infinite; }}
    @keyframes gc {{ 0%,88% {{ transform: translate(3px,0) }} 89% {{ transform: translate(10px,-2px) }} 92% {{ transform: translate(-8px,1px) }} 95%,100% {{ transform: translate(3px,0) }} }}
    .slice {{ animation: slice 4.6s steps(1) infinite; }}
    @keyframes slice {{ 0%,90% {{ transform: translateX(0) }} 91% {{ transform: translateX(-22px) }} 93% {{ transform: translateX(16px) }} 95% {{ transform: translateX(-6px) }} 97%,100% {{ transform: translateX(0) }} }}
    .bar {{ animation: bar 6s steps(1) infinite; opacity: 0; }}
    @keyframes bar {{ 0%,60% {{ opacity: 0; transform: translateY(0) }} 61% {{ opacity: .8; transform: translateY(40px) }} 63% {{ opacity: .6; transform: translateY(150px) }} 65%,100% {{ opacity: 0 }} }}
    .blink {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0 }} }}
    .type {{ animation: type 2.6s steps(22) .6s both; transform-box: fill-box; transform-origin: right; }}
    @keyframes type {{ from {{ transform: scaleX(1) }} to {{ transform: scaleX(0) }} }}
    .in {{ animation: in .9s ease-out .2s both; }}
    @keyframes in {{ 0% {{ opacity: 0 }} 20% {{ opacity: .6 }} 25% {{ opacity: .1 }} 45% {{ opacity: .9 }} 50% {{ opacity: .3 }} 100% {{ opacity: 1 }} }}
  </style>
</defs>
<g clip-path="url(#round)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <g class="hex" fill="{DIM}" font-size="12">{''.join(hexdump)}</g>
  <ellipse cx="600" cy="150" rx="420" ry="120" fill="url(#redglow)"/>
  <g class="crt">
    {''.join(corners)}
    <text x="56" y="46" font-size="13" fill="{GREY}">[ SESSÃO 0x1A3F ]  ACESSO: <tspan fill="{RED}">AUTORIZADO</tspan></text>
    <text x="{W - 56}" y="46" font-size="13" fill="{GREY}" text-anchor="end"><tspan class="blink" fill="{RED}">●</tspan> AO VIVO</text>
    <text x="600" y="84" font-size="17" fill="{GREY}" text-anchor="middle">&gt; conexão estabelecida<tspan class="blink" fill="{RED}">_</tspan></text>
    <g class="in">
      <text {title_attrs} fill="{RED}" class="gr" opacity=".85">{name}</text>
      <text {title_attrs} fill="{CYAN}" class="gc" opacity=".45">{name}</text>
      <text {title_attrs} fill="{WHITE}">{name}</text>
      {''.join(slices)}
    </g>
    <rect class="blink" x="890" y="104" width="44" height="78" fill="{RED}"/>
    <g>
      <text x="600" y="232" font-size="18" fill="{RED}" text-anchor="middle" letter-spacing="3">ANALISTA SOC  //  BLUE TEAM  //  DETECÇÃO &amp; RESPOSTA</text>
      <rect class="type" x="225" y="212" width="750" height="28" fill="{BG}"/>
    </g>
    <text x="56" y="{H - 40}" font-size="14" fill="{GREY}"><tspan fill="{RED}">root@soc</tspan>:~# tail -f /var/log/siem.log</text>
    <text x="{W - 56}" y="{H - 40}" font-size="14" fill="{GREY}" text-anchor="end">UTC-03 // JARINU-SP // BR</text>
  </g>
  <rect class="bar" x="0" y="60" width="{W}" height="3" fill="{RED}"/>
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
  <rect width="{W}" height="{H}" fill="url(#vig)"/>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="none" stroke="{BORDER}"/>
</g>
</svg>
'''
    (OUT / "banner.svg").write_text(svg, encoding="utf-8")


# ================================================================= terminal
def terminal():
    P = f'<tspan fill="{RED}" font-weight="700">root@soc</tspan><tspan fill="{GREY}">:~# </tspan>'
    lines = [
        ("cmd", "whoami"),
        ("out", [("erik lima", WHITE), (" — analista SOC em formação | blue team", GREY)]),
        ("cmd", "cat /opt/foco.txt"),
        ("out", [("[+] ", RED), ("Monitoramento e triagem de alertas em SIEM", WHITE)]),
        ("out", [("[+] ", RED), ("Análise de logs, tráfego e endpoints", WHITE)]),
        ("out", [("[+] ", RED), ("Resposta a incidentes e threat hunting", WHITE)]),
        ("out", [("[+] ", RED), ("MITRE ATT&CK e automação com Python", WHITE)]),
        ("cmd", "grep -c 'Failed password' /var/log/auth.log"),
        ("out", [("4096", AMBER), ("  ← alguém está batendo na porta errada.", GREY)]),
        ("cmd", "./status.sh"),
        ("out", [("[", GREY), ("●", RED), ("] ", GREY), ("online — aberto a oportunidades como analista SOC", WHITE)]),
    ]
    TW, LH, TOP = 780, 28, 72
    TH = TOP + LH * (len(lines) + 1) + 6
    rows, t = [], 0.4
    for i, (kind, content) in enumerate(lines):
        y = TOP + i * LH
        if kind == "cmd":
            n = len(content)
            dur = round(0.045 * n + 0.2, 2)
            rows.append(
                f'<g class="ln" style="animation-delay:{t}s"><text x="24" y="{y}">{P}</text>'
                f'<text x="140" y="{y}" fill="{WHITE}">{esc(content)}</text>'
                f'<rect class="type" x="138" y="{y - 20}" width="{n * 10 + 30}" height="27" fill="{PANEL}" '
                f'style="animation-delay:{t + 0.2}s;animation-duration:{dur}s;animation-timing-function:steps({n})"/></g>'
            )
            t += dur + 0.5
        else:
            spans = "".join(f'<tspan fill="{c}">{esc(txt)}</tspan>' for txt, c in content)
            rows.append(f'<g class="ln" style="animation-delay:{t}s"><text x="24" y="{y}">{spans}</text></g>')
            t += 0.25
    yc = TOP + len(lines) * LH
    rows.append(f'<g class="ln" style="animation-delay:{t}s"><text x="24" y="{yc}">{P}<tspan class="cur" fill="{RED}">█</tspan></text></g>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TH}" viewBox="0 0 {TW} {TH}" role="img" aria-label="Terminal: quem é o Erik">
<defs>{SCANLINES}<clipPath id="r"><rect width="{TW}" height="{TH}" rx="10"/></clipPath></defs>
<style>
  text {{ font-family: {FONT}; font-size: 16px; white-space: pre; }}
  .ln {{ opacity: 0; animation: show .01s linear forwards; }}
  @keyframes show {{ to {{ opacity: 1 }} }}
  .type {{ animation-name: type; animation-fill-mode: forwards; transform-box: fill-box; transform-origin: right; }}
  @keyframes type {{ to {{ transform: scaleX(0) }} }}
  .cur {{ animation: blink 1s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0 }} }}
</style>
<g clip-path="url(#r)">
<rect width="{TW}" height="{TH}" fill="{PANEL}"/>
<rect width="{TW}" height="36" fill="#121212"/>
<rect x="16" y="13" width="10" height="10" fill="{RED}"/><rect x="32" y="13" width="10" height="10" fill="{DGREY}"/><rect x="48" y="13" width="10" height="10" fill="{DGREY}"/>
<text x="{TW // 2}" y="23" text-anchor="middle" fill="{GREY}" style="font-size:13px">root@soc: ~  —  ssh 10.0.0.1</text>
{''.join(rows)}
<rect width="{TW}" height="{TH}" fill="url(#scan)"/>
</g>
<rect x=".5" y=".5" width="{TW - 1}" height="{TH - 1}" rx="10" fill="none" stroke="{BORDER}"/>
</svg>
'''
    (OUT / "terminal.svg").write_text(svg, encoding="utf-8")


# =============================================================== painel SOC
EVENTOS = [
    ("CRIT", "Ransomware IOC detectado em WKS-014 — host isolado"),
    ("HIGH", "Brute force SSH de 203.0.113.42 — IP bloqueado"),
    ("MED", "Port scan 198.51.100.7 → DMZ (T1046)"),
    ("LOW", "Login fora do horário: user j.silva"),
    ("INFO", "Regra de firewall atualizada: FW-EDGE-01"),
    ("HIGH", "PowerShell codificado em SRV-APP02 (T1059.001)"),
    ("MED", "Phishing em quarentena: fatura_2026.zip"),
    ("CRIT", "Beacon C2 para 192.0.2.66 bloqueado (T1071)"),
    ("LOW", "MFA negado 5x: user m.costa"),
    ("INFO", "Assinaturas do IDS atualizadas (Suricata)"),
    ("HIGH", "Escalação de privilégio em SRV-DB01 (T1068)"),
    ("MED", "DNS suspeito: a8f3.xyz-cdn.top (T1071.004)"),
    ("INFO", "Backup verificado: integridade OK"),
    ("HIGH", "Credential dumping: acesso ao LSASS (T1003.001)"),
    ("LOW", "Novo dispositivo USB conectado em WKS-022"),
    ("MED", "Upload anômalo de 2.3 GB p/ nuvem (T1567)"),
    ("INFO", "INC-0042 encerrado — falso positivo"),
    ("CRIT", "Movimentação lateral via SMB (T1021.002)"),
    ("LOW", "Certificado TLS expira em 7 dias: vpn01"),
    ("INFO", "Troca de turno SOC: handover concluído"),
]
SEV = {"CRIT": ("#ff2a2a", "#2a0000"), "HIGH": ("#ff6a3d", "#2a1000"), "MED": (AMBER, "#2a1d00"),
       "LOW": ("#9a9a9a", "#1a1a1a"), "INFO": ("#5f8fb3", "#0d1820")}


def soc_monitor():
    W, H = 1000, 470
    LX, LW, TOP, BOT = 18, 600, 96, 452
    LH = 26
    feed = []
    h, m, s = 2, 14, 7
    for k in range(len(EVENTOS) * 2):
        sev, msg = EVENTOS[k % len(EVENTOS)]
        fg, bg = SEV[sev]
        y = TOP + 18 + k * LH
        s += rnd.randint(3, 40)
        m += s // 60; s %= 60
        h += m // 60; m %= 60
        feed.append(
            f'<text x="{LX + 12}" y="{y}" fill="{DGREY}">{h:02d}:{m:02d}:{s:02d}</text>'
            f'<rect x="{LX + 96}" y="{y - 13}" width="50" height="18" rx="2" fill="{bg}" stroke="{fg}" stroke-width=".8"/>'
            f'<text x="{LX + 121}" y="{y}" fill="{fg}" text-anchor="middle" font-size="11" font-weight="700">{sev}</text>'
            f'<text x="{LX + 158}" y="{y}" fill="{"#d0d0d0" if sev in ("CRIT", "HIGH") else "#9a9a9a"}">{esc(msg)}</text>'
        )
    loop = len(EVENTOS) * LH

    RX, RW = 636, 346
    kpis = [("EVENTOS / 24H", ["1.2M"]), ("ALERTAS ABERTOS", ["37", "38", "36", "39"]),
            ("INCIDENTES", ["2"]), ("MTTR", ["14 min"])]
    kp = []
    for i, (lbl, vals) in enumerate(kpis):
        x = RX + (i % 2) * (RW // 2 + 4)
        y = 54 + (i // 2) * 66
        kp.append(f'<rect x="{x}" y="{y}" width="{RW // 2 - 4}" height="58" fill="{PANEL}" stroke="{BORDER}"/>'
                  f'<text x="{x + 12}" y="{y + 20}" fill="{GREY}" font-size="11" letter-spacing="1">{lbl}</text>')
        col = RED if i in (1, 2) else WHITE
        if len(vals) == 1:
            kp.append(f'<text x="{x + 12}" y="{y + 48}" fill="{col}" font-size="24" font-weight="700">{vals[0]}</text>')
        else:
            n = len(vals)
            for j, v in enumerate(vals):
                kp.append(f'<text class="cyc" x="{x + 12}" y="{y + 48}" fill="{col}" font-size="24" font-weight="700" '
                          f'style="animation-duration:{n * 2}s;animation-delay:{j * 2 - n * 2}s">{v}</text>')

    # gráfico de tráfego
    GY, GH = 206, 92
    pts, v = [], 50.0
    N = 60
    for i in range(N):
        v = max(10, min(85, v + rnd.uniform(-12, 12)))
        if i in (17, 46):
            v = 92
        pts.append(v)
    pts += pts  # repete para o loop
    step = RW / (N - 1)
    poly = " ".join(f"{RX + i * step:.1f},{GY + GH - p * GH / 100:.1f}" for i, p in enumerate(pts))
    grid = "".join(f'<line x1="{RX}" x2="{RX + RW}" y1="{GY + j * GH / 4}" y2="{GY + j * GH / 4}" stroke="#151515"/>' for j in range(5))

    # MITRE ATT&CK
    tactics = ["RE", "RD", "IA", "EX", "PE", "PR", "DE", "CA", "DI", "LM", "CO", "C2", "EF", "IM"]
    MY = 346
    cell = 22
    heat = []
    for c, tname in enumerate(tactics):
        x = RX + c * (cell + 2.7)
        heat.append(f'<text x="{x + cell / 2}" y="{MY}" fill="{GREY}" font-size="10" text-anchor="middle">{tname}</text>')
        for r in range(4):
            lvl = rnd.choice([0, 0, 1, 1, 2, 3, 4])
            col = ["#141414", "#3a0808", "#6e0e0e", "#b01515", RED][lvl]
            cls = ' class="hot"' if lvl == 4 else ""
            d = round(rnd.uniform(0, 2), 2)
            heat.append(f'<rect{cls} x="{x}" y="{MY + 8 + r * (cell + 3)}" width="{cell}" height="{cell}" fill="{col}" style="animation-delay:{d}s"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Painel SOC simulado: feed de eventos, alertas, tráfego e MITRE ATT&amp;CK">
<defs>
  {SCANLINES}
  <clipPath id="r"><rect width="{W}" height="{H}" rx="10"/></clipPath>
  <clipPath id="feed"><rect x="{LX}" y="{TOP}" width="{LW}" height="{BOT - TOP}"/></clipPath>
  <clipPath id="graf"><rect x="{RX}" y="{GY}" width="{RW}" height="{GH}"/></clipPath>
  <linearGradient id="fadeT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{PANEL}" stop-opacity="0"/></linearGradient>
  <linearGradient id="fadeB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PANEL}" stop-opacity="0"/><stop offset="1" stop-color="{PANEL}"/></linearGradient>
  <linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{RED}" stop-opacity=".35"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient>
  <style>
    text {{ font-family: {FONT}; font-size: 13px; white-space: pre; }}
    .feed {{ animation: feed {len(EVENTOS) * 2.2}s linear infinite; }}
    @keyframes feed {{ from {{ transform: translateY(0) }} to {{ transform: translateY(-{loop}px) }} }}
    .graf {{ animation: graf 14s linear infinite; }}
    @keyframes graf {{ from {{ transform: translateX(0) }} to {{ transform: translateX(-{RW + step:.1f}px) }} }}
    .blink {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0 }} }}
    .hot {{ animation: hot 1.6s ease-in-out infinite; }}
    @keyframes hot {{ 0%,100% {{ opacity: 1 }} 50% {{ opacity: .45 }} }}
    .cyc {{ opacity: 0; animation-name: cyc; animation-iteration-count: infinite; animation-timing-function: steps(1); }}
    @keyframes cyc {{ 0% {{ opacity: 1 }} 25%,100% {{ opacity: 0 }} }}
    .threat {{ animation: threat 2s ease-in-out infinite; }}
    @keyframes threat {{ 0%,100% {{ opacity: 1 }} 50% {{ opacity: .55 }} }}
  </style>
</defs>
<g clip-path="url(#r)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="36" fill="#101010"/>
  <rect x="16" y="12" width="12" height="12" fill="{RED}"/>
  <text x="38" y="23" fill="{WHITE}" font-weight="700" letter-spacing="2">SOC // MONITORAMENTO</text>
  <text class="threat" x="{W // 2 + 40}" y="23" fill="{RED}" text-anchor="middle" font-weight="700" letter-spacing="1">▲ NÍVEL DE AMEAÇA: ELEVADO</text>
  <text x="{W - 16}" y="23" fill="{GREY}" text-anchor="end">simulação  <tspan class="blink" fill="{RED}">●</tspan> AO VIVO</text>

  <rect x="{LX}" y="54" width="{LW}" height="{BOT - 54}" fill="{PANEL}" stroke="{BORDER}"/>
  <text x="{LX + 12}" y="76" fill="{GREY}" font-size="11" letter-spacing="1">FEED DE EVENTOS — SIEM</text>
  <text x="{LX + LW - 12}" y="76" fill="{DGREY}" font-size="11" text-anchor="end">index=main | sort -_time</text>
  <g clip-path="url(#feed)"><g class="feed">{''.join(feed)}</g></g>
  <rect x="{LX + 1}" y="{TOP}" width="{LW - 2}" height="24" fill="url(#fadeT)"/>
  <rect x="{LX + 1}" y="{BOT - 30}" width="{LW - 2}" height="30" fill="url(#fadeB)"/>

  {''.join(kp)}

  <text x="{RX}" y="{GY - 8}" fill="{GREY}" font-size="11" letter-spacing="1">TRÁFEGO DE REDE — EDGE</text>
  <rect x="{RX}" y="{GY}" width="{RW}" height="{GH}" fill="{PANEL}" stroke="{BORDER}"/>
  {grid}
  <g clip-path="url(#graf)"><g class="graf">
    <polygon points="{RX},{GY + GH} {poly} {RX + (len(pts) - 1) * step:.1f},{GY + GH}" fill="url(#area)"/>
    <polyline points="{poly}" fill="none" stroke="{RED}" stroke-width="1.6"/>
  </g></g>

  <text x="{RX}" y="{MY - 18}" fill="{GREY}" font-size="11" letter-spacing="1">MITRE ATT&amp;CK — TÁTICAS OBSERVADAS</text>
  {''.join(heat)}
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="10" fill="none" stroke="{BORDER}"/>
</svg>
'''
    (OUT / "soc-monitor.svg").write_text(svg, encoding="utf-8")


# =================================================================== rodapé
def rodape():
    W, H = 1200, 90
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="fim da transmissão">
<style>
  text {{ font-family: {FONT}; }}
  .blink {{ animation: blink 1s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0 }} }}
  .g {{ animation: g 3.5s steps(1) infinite; }}
  @keyframes g {{ 0%,90% {{ transform: translateX(0) }} 91% {{ transform: translateX(-10px) }} 94% {{ transform: translateX(6px) }} 97%,100% {{ transform: translateX(0) }} }}
</style>
<rect width="{W}" height="{H}" fill="{BG}" rx="10"/>
<line class="g" x1="40" x2="{W - 40}" y1="26" y2="26" stroke="{RED}" stroke-width="2"/>
<line x1="40" x2="{W - 40}" y1="30" y2="30" stroke="{DRED}" stroke-width="1"/>
<text x="600" y="62" text-anchor="middle" font-size="16" fill="{GREY}"><tspan fill="{RED}">[ EOF ]</tspan>  conexão encerrada. continue monitorando<tspan class="blink" fill="{RED}">_</tspan></text>
</svg>
'''
    (OUT / "footer.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    banner()
    terminal()
    soc_monitor()
    rodape()
    print("ok:", ", ".join(p.name for p in sorted(OUT.glob("*.svg"))))
