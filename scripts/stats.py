"""Gera assets/stats.svg com dados reais do GitHub (roda no GitHub Actions a cada 12h).

Uso: GITHUB_TOKEN=... python scripts/stats.py <usuario>
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

USER = sys.argv[1] if len(sys.argv) > 1 else "ErikLima173"
OUT = Path(__file__).resolve().parent.parent / "assets" / "stats.svg"

BG, PANEL, BORDER = "#050505", "#0b0b0b", "#1f1f1f"
RED, WHITE, GREY, DGREY = "#ff2a2a", "#e8e8e8", "#7a7a7a", "#3d3d3d"
FONT = "'Fira Code','JetBrains Mono','Cascadia Code',Consolas,'Courier New',monospace"

QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes { stargazerCount languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
  }
}
"""


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(data["errors"])
    return data["data"]["user"]


def streaks(days):
    counts = [(d["date"], d["contributionCount"]) for d in days]
    longest = cur = 0
    for _, c in counts:
        cur = cur + 1 if c else 0
        longest = max(longest, cur)
    current = 0
    items = counts[:]
    if items and items[-1][1] == 0:  # hoje ainda sem contribuição não quebra a sequência
        items = items[:-1]
    for _, c in reversed(items):
        if not c:
            break
        current += 1
    return current, longest


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render(u):
    cc = u["contributionsCollection"]
    cal = cc["contributionCalendar"]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    cur, longest = streaks(days)
    repos = u["repositories"]
    stars = sum(n["stargazerCount"] for n in repos["nodes"])
    langs = {}
    for n in repos["nodes"]:
        for e in n["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    total = sum(langs.values()) or 1
    top = [l for l in sorted(langs.items(), key=lambda x: -x[1]) if l[1] / total >= 0.005][:6]
    weekly = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]]

    W, H = 1000, 326
    kpis = [
        ("CONTRIBUIÇÕES (12M)", cal["totalContributions"]),
        ("COMMITS (12M)", cc["totalCommitContributions"]),
        ("PULL REQUESTS", cc["totalPullRequestContributions"]),
        ("REPOSITÓRIOS", repos["totalCount"]),
        ("SEQUÊNCIA ATUAL", f"{cur} d"),
        ("MAIOR SEQUÊNCIA", f"{longest} d"),
    ]
    kp = []
    for i, (lbl, val) in enumerate(kpis):
        x = 18 + (i % 3) * 196
        y = 54 + (i // 3) * 74
        kp.append(
            f'<rect x="{x}" y="{y}" width="188" height="66" fill="{PANEL}" stroke="{BORDER}"/>'
            f'<text x="{x + 12}" y="{y + 22}" fill="{GREY}" font-size="11" letter-spacing="1">{lbl}</text>'
            f'<text class="n" x="{x + 12}" y="{y + 52}" fill="{RED if i in (0, 4) else WHITE}" font-size="26" font-weight="700" style="animation-delay:{i * 0.12}s">{val}</text>'
        )

    LX = 620
    lg = [f'<text x="{LX}" y="70" fill="{GREY}" font-size="11" letter-spacing="1">LINGUAGENS — REPOS PÚBLICOS</text>']
    for i, (name, size) in enumerate(top):
        pct = size / total * 100
        y = 92 + i * 22
        bw = max(2, 200 * pct / 100)
        lg.append(
            f'<text x="{LX}" y="{y + 10}" fill="{WHITE}" font-size="12">{esc(name)}</text>'
            f'<rect x="{LX + 104}" y="{y}" width="200" height="11" fill="#141414"/>'
            f'<rect class="b" x="{LX + 104}" y="{y}" width="{bw:.1f}" height="11" fill="{RED}" opacity="{1 - i * 0.12:.2f}" style="animation-delay:{i * 0.1}s"/>'
            f'<text x="{LX + 362}" y="{y + 10}" fill="{GREY}" font-size="12" text-anchor="end">{pct:.1f}%</text>'
        )

    # atividade semanal
    BX, BY, BW, BH = 18, 234, 964, 70
    mx = max(weekly) or 1
    step = BW / len(weekly)
    bars = []
    for i, v in enumerate(weekly):
        h = 2 if v == 0 else max(4, BH * v / mx)
        col = DGREY if v == 0 else (RED if v >= mx * 0.6 else "#a01818")
        bars.append(f'<rect class="w" x="{BX + i * step + 1:.1f}" y="{BY + BH - h:.1f}" width="{step - 3:.1f}" height="{h:.1f}" fill="{col}" style="animation-delay:{i * 0.015:.2f}s"/>')

    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).strftime("%d/%m/%Y %H:%M")
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Relatório de atividade no GitHub de {USER}">
<defs>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity=".3"/></pattern>
  <clipPath id="r"><rect width="{W}" height="{H}" rx="10"/></clipPath>
  <style>
    text {{ font-family: {FONT}; font-size: 13px; }}
    .n {{ animation: n .8s steps(4) both; }}
    @keyframes n {{ 0% {{ opacity: 0 }} 50% {{ opacity: .4 }} 100% {{ opacity: 1 }} }}
    .b {{ animation: b 1s ease-out both; transform-box: fill-box; transform-origin: left; }}
    @keyframes b {{ from {{ transform: scaleX(0) }} to {{ transform: scaleX(1) }} }}
    .w {{ animation: w .6s ease-out both; transform-box: fill-box; transform-origin: bottom; }}
    @keyframes w {{ from {{ transform: scaleY(0) }} to {{ transform: scaleY(1) }} }}
    .blink {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0 }} }}
  </style>
</defs>
<g clip-path="url(#r)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="36" fill="#101010"/>
  <rect x="16" y="12" width="12" height="12" fill="{RED}"/>
  <text x="38" y="23" fill="{WHITE}" font-weight="700" letter-spacing="2">RELATÓRIO DE ATIVIDADE // {esc(USER)}</text>
  <text x="{W - 16}" y="23" fill="{GREY}" text-anchor="end">atualizado {now} <tspan class="blink" fill="{RED}">●</tspan></text>
  {''.join(kp)}
  {''.join(lg)}
  <text x="{BX}" y="{BY - 10}" fill="{GREY}" font-size="11" letter-spacing="1">ATIVIDADE SEMANAL — ÚLTIMAS 52 SEMANAS</text>
  <text x="{BX + BW}" y="{BY - 10}" fill="{DGREY}" font-size="11" text-anchor="end">★ {stars}  ·  seguidores {u["followers"]["totalCount"]}</text>
  {''.join(bars)}
  <line x1="{BX}" x2="{BX + BW}" y1="{BY + BH + 1}" y2="{BY + BH + 1}" stroke="{BORDER}"/>
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="10" fill="none" stroke="{BORDER}"/>
</svg>
'''
    OUT.write_text(svg, encoding="utf-8")
    print("ok:", OUT)


if __name__ == "__main__":
    render(fetch())
