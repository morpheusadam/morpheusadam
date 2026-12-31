#!/usr/bin/env python3
"""Builds the animated SVGs of the profile README (assets/*.svg).

Static pieces (hero, terminal, timeline, skills, pills) are drawn from the data
below; live pieces (stats, project cards) read the GitHub API. Run by
.github/workflows/profile.yml every day, or by hand: python scripts/build.py
"""
import html, json, os, random, urllib.request
from datetime import date

USER = "morpheusadam"
OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
GREEN, DIM, RED, BLUE, BG = "#00FF41", "#0b3d1a", "#FF3B3B", "#3B82F6", "#050806"
MONO = "'JetBrains Mono','Fira Code','Cascadia Code',Consolas,'DejaVu Sans Mono',monospace"
SANS = "'Segoe UI','Inter',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"
RM = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"

FLAGSHIPS = [  # repo, one-line pitch (shown on the card)
    ("Dualyrics", "Live translated subtitles for anything you hear on Windows. Built with AI."),
    ("nava-music", "Fast, ad-free YouTube Music desktop player. Rust + Tauri v2, built with AI."),
    ("sotun", "Agent-first, model-driven engine for multi-tenant business software. Rust."),
    ("v2ray-config", "Free V2Ray/Xray configs rebuilt daily, plus Android and Windows clients."),
    ("v2rayV", "V2Ray/Xray client for Android that finds working servers for you."),
    ("PlayTube", "Self-hosted video CMS and sharing platform with live streaming."),
    ("LaravelCommerce", "Laravel 11 e-commerce platform: storefront, admin, multi-vendor."),
    ("laravel-rtl-admin", "Laravel 11 admin dashboard built right-to-left first (Persian, Arabic)."),
    ("TeleGuard", "Laravel Telegram group bot: automated moderation and an admin panel."),
    ("sarbast", "Offline-first accounting software with a gold and jewelry edition."),
    ("morpheus-toolbox", "Small AI, media, network and Windows tools I built for my own daily use."),
    ("awesome-claude-token-optimizer", "Hooks, routing and an A/B script that cut Claude Code token use."),
]
LANG_COLORS = {"Rust": "#dea584", "Python": "#3572A5", "JavaScript": "#f1e05a", "TypeScript": "#3178c6",
               "Kotlin": "#A97BFF", "C#": "#178600", "PHP": "#4F5D95", "Go": "#00ADD8", "Java": "#b07219"}


def esc(s):
    return html.escape(str(s), quote=True)


def write(name, body):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(body)


def svg(w, h, style, inner, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>'
            f'<style>{style}{RM}</style>{inner}</svg>\n')


# ---------------------------------------------------------------- hero
def hero():
    w, h = 1200, 330
    rnd = random.Random(7)
    glyphs = "01アカサタナハマヤラワｱｲｳｴｵ<>{}#$λ"
    cols = []
    for i in range(0, w, 22):
        chars = "".join(rnd.choice(glyphs) for _ in range(26))
        dur = rnd.uniform(6, 14)
        delay = -rnd.uniform(0, dur)
        op = rnd.uniform(.12, .45)
        tspans = "".join(f'<tspan x="{i}" dy="18">{esc(c)}</tspan>' for c in chars)
        cols.append(f'<text class="rain" style="animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s;'
                    f'opacity:{op:.2f}" y="-470">{tspans}</text>')
    roles = ["AI Systems Engineer", "LLM apps · RAG · voice agents",
             "Rust · Go · Python · PHP/Laravel", "11 years shipping production code"]
    n, slot = len(roles), 4
    total = n * slot
    lines, css_lines = [], []
    for k, r in enumerate(roles):
        a, b = k * slot / total * 100, (k + 1) * slot / total * 100
        css_lines.append(f"@keyframes r{k}{{0%,{a:.2f}%{{opacity:0}}{a+.01:.2f}%,{b-.5:.2f}%{{opacity:1}}"
                         f"{b:.2f}%,100%{{opacity:0}}}}"
                         f".r{k}{{animation:r{k} {total}s infinite;opacity:0}}"
                         f".r{k} .cover{{animation:type {slot}s steps({len(r)},end) {k*slot}s infinite}}")
        tw = len(r) * 15.6
        lines.append(f'<g class="r{k}"><text x="600" y="232" text-anchor="middle" class="role">{esc(r)}</text>'
                     f'<rect class="cover" x="{600 - tw/2:.0f}" y="208" width="{tw:.0f}" height="34" fill="{BG}"/></g>')
    style = (f".rain{{font:16px {MONO};fill:{GREEN};animation:fall linear infinite}}"
             "@keyframes fall{from{transform:translateY(0)}to{transform:translateY(800px)}}"
             f".name{{font:800 64px {SANS};fill:#eafff0;letter-spacing:4px}}"
             f".glitch1{{fill:{RED};opacity:.55;animation:g1 3.2s infinite steps(1)}}"
             f".glitch2{{fill:{BLUE};opacity:.55;animation:g2 3.2s infinite steps(1)}}"
             "@keyframes g1{0%,88%,100%{transform:translate(0,0)}90%{transform:translate(-4px,1px)}93%{transform:translate(3px,-2px)}96%{transform:translate(-2px,0)}}"
             "@keyframes g2{0%,88%,100%{transform:translate(0,0)}90%{transform:translate(4px,-1px)}93%{transform:translate(-3px,2px)}96%{transform:translate(2px,0)}}"
             f".role{{font:600 26px {MONO};fill:{GREEN}}}"
             "@keyframes type{from{transform:translateX(0)}to{transform:translateX(100%)}}"
             f".tag{{font:14px {MONO};fill:#9fe8b4}}.wake{{font:14px {MONO};fill:{GREEN};opacity:.85}}"
             ".scan{animation:scan 6s linear infinite}@keyframes scan{from{transform:translateY(-40px)}to{transform:translateY(340px)}}"
             + "".join(css_lines))
    inner = (f'<defs><radialGradient id="v" cx="50%" cy="50%" r="65%"><stop offset="0" stop-color="{BG}" stop-opacity=".1"/>'
             f'<stop offset="1" stop-color="#000" stop-opacity=".95"/></radialGradient>'
             f'<linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="{GREEN}" stop-opacity=".10"/></linearGradient>'
             f'<filter id="glow"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
             f'<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>'
             f'<g>{"".join(cols)}</g><rect width="{w}" height="{h}" rx="14" fill="url(#v)"/>'
             f'<rect class="scan" width="{w}" height="40" fill="url(#s)"/>'
             f'<text x="28" y="38" class="wake">&gt; wake up. follow the white rabbit_</text>'
             f'<g filter="url(#glow)"><text x="600" y="160" text-anchor="middle" class="name glitch1">MORPHEUS ADAM</text>'
             f'<text x="600" y="160" text-anchor="middle" class="name glitch2">MORPHEUS ADAM</text>'
             f'<text x="600" y="160" text-anchor="middle" class="name">MORPHEUS ADAM</text></g>'
             + "".join(lines) +
             f'<text x="600" y="300" text-anchor="middle" class="tag">morpheusadam · remote / B2B · bineret.com</text>'
             f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" fill="none" stroke="{GREEN}" stroke-opacity=".35"/>')
    write("hero.svg", svg(w, h, style, inner, "Morpheus Adam: AI Systems Engineer"))


# ---------------------------------------------------------------- terminal
def terminal():
    rows = [
        ("$", "whoami"),
        ("", "Morpheus Adam. AI systems engineer, backend developer since 2015."),
        ("$", "cat focus.txt"),
        ("", "LLM apps, RAG knowledge bases, voice agents, and the backend under them."),
        ("$", "ls ~/stack"),
        ("", "rust  go  python  php/laravel  typescript  react  tauri  kotlin  linux"),
        ("$", "./now.sh"),
        ("", "Building Sotun (agent-first engine), ZeonYar, Nava Music, AI voice agents."),
        ("$", "cat contact.txt"),
        ("", "bineret.com  ·  t.me/Bineretweb  ·  open to remote work"),
    ]
    w, lh, top = 900, 28, 66
    h = top + lh * len(rows) + 40
    out, css = [], []
    t = .4
    for i, (p, txt) in enumerate(rows):
        y = top + i * lh
        if p:
            dur = max(.5, len(txt) * .06)
            css.append(f".l{i}{{animation:show .01s {t:.2f}s backwards}}"
                       f".l{i} .cv{{animation:type {dur:.2f}s steps({len(txt)},end) {t:.2f}s backwards}}")
            out.append(f'<g class="l{i}"><text x="28" y="{y}" class="p">➜ <tspan class="d">~</tspan> '
                       f'<tspan class="c">{esc(txt)}</tspan></text>'
                       f'<rect class="cv" x="{28 + 4*10.2:.0f}" y="{y-19}" width="{len(txt)*10.2+4:.0f}" height="26" fill="#0a0f0b"/></g>')
            t += dur + .25
        else:
            css.append(f".l{i}{{animation:show .3s {t:.2f}s backwards}}")
            out.append(f'<text x="28" y="{y}" class="o l{i}">{esc(txt)}</text>')
            t += .45
    cy = top + lh * len(rows)
    out.append(f'<text x="28" y="{cy}" class="p">➜ <tspan class="d">~</tspan> <tspan class="cur">▋</tspan></text>')
    style = (f".p{{font:17px {MONO};fill:{GREEN}}}.d{{fill:{BLUE}}}.c{{fill:#e8ffe9}}.o{{font:17px {MONO};fill:#9fe8b4}}"
             "@keyframes show{from{opacity:0}to{opacity:1}}"
             "@keyframes type{from{transform:translateX(0)}to{transform:translateX(100%)}}"
             f".cur{{fill:{GREEN};animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}"
             f".ttl{{font:13px {MONO};fill:#7a8b7d}}" + "".join(css))
    inner = (f'<rect width="{w}" height="{h}" rx="12" fill="#0a0f0b" stroke="{GREEN}" stroke-opacity=".3"/>'
             f'<rect width="{w}" height="36" rx="12" fill="#121a14"/><rect y="24" width="{w}" height="12" fill="#121a14"/>'
             f'<circle cx="22" cy="18" r="6" fill="#ff5f57"/><circle cx="42" cy="18" r="6" fill="#febc2e"/><circle cx="62" cy="18" r="6" fill="#28c840"/>'
             f'<text x="{w/2}" y="23" text-anchor="middle" class="ttl">morpheus@zion: ~</text>' + "".join(out))
    write("terminal.svg", svg(w, h, style, inner, "whoami: Morpheus Adam, AI systems engineer"))


# ---------------------------------------------------------------- timeline
def timeline():
    events = [
        ("2015", "Freelance backend", ["Laravel, WordPress, Django", "for small businesses"]),
        ("2019", "IT team lead", ["5-person team, Linux,", "Asterisk VoIP, web systems"]),
        ("2023", "First RAG system", ["Built a company AI system", "from scratch, in production"]),
        ("2025", "Persian voice agent", ["AI phone receptionist", "on real customer calls"]),
        ("2026", "Open-source wave", ["Sotun, ZeonYar, Nava,", "v2ray tools, UK client work"]),
    ]
    w, h, y0 = 1200, 300, 150
    xs = [120 + i * 240 for i in range(len(events))]
    out = [f'<line x1="60" y1="{y0}" x2="1140" y2="{y0}" class="base"/>',
           f'<line x1="60" y1="{y0}" x2="1140" y2="{y0}" class="draw" pathLength="1"/>']
    css = []
    for i, (yr, head, sub) in enumerate(events):
        x, d = xs[i], .4 + i * .55
        up = i % 2 == 0
        ty = y0 - 92 if up else y0 + 50
        css.append(f".e{i}{{animation:pop .5s {d:.2f}s backwards}}")
        sub_t = "".join(f'<text x="{x}" y="{ty + 44 + j*18}" text-anchor="middle" class="sub">{esc(s)}</text>' for j, s in enumerate(sub))
        out.append(f'<g class="e{i}"><circle cx="{x}" cy="{y0}" r="15" class="halo"/><circle cx="{x}" cy="{y0}" r="8" class="dot"/>'
                   f'<line x1="{x}" y1="{y0 + (-12 if up else 12)}" x2="{x}" y2="{ty + (52 if up else -20)}" class="stem"/>'
                   f'<text x="{x}" y="{ty}" text-anchor="middle" class="yr">{yr}</text>'
                   f'<text x="{x}" y="{ty + 22}" text-anchor="middle" class="hd">{esc(head)}</text>{sub_t}</g>')
    style = (f".base{{stroke:{DIM};stroke-width:4}}.draw{{stroke:{GREEN};stroke-width:4;stroke-dasharray:1;stroke-dashoffset:0;"
             "animation:draw 3s ease-out backwards}@keyframes draw{from{stroke-dashoffset:1}}"
             f".dot{{fill:{GREEN}}}.halo{{fill:{GREEN};opacity:.18;transform-box:fill-box;transform-origin:center;animation:pulse 2.4s infinite}}"
             "@keyframes pulse{50%{transform:scale(1.6);opacity:.05}}"
             f".stem{{stroke:{GREEN};stroke-opacity:.35;stroke-dasharray:3 4}}"
             f".yr{{font:700 22px {MONO};fill:{GREEN}}}.hd{{font:600 16px {SANS};fill:#eafff0}}.sub{{font:13px {SANS};fill:#9fb8a5}}"
             "@keyframes pop{from{opacity:0;transform:translateY(8px)}}" + "".join(css))
    inner = (f'<rect width="{w}" height="{h}" rx="14" fill="{BG}" stroke="{GREEN}" stroke-opacity=".3"/>'
             f'<text x="28" y="34" class="hd" style="fill:{GREEN};font-family:{MONO}">// career.log</text>' + "".join(out))
    write("timeline.svg", svg(w, h, style, inner, "Career timeline 2015 to 2026"))


# ---------------------------------------------------------------- skills
def skills():
    groups = [
        ("AI systems", "LLM APIs (OpenAI, Anthropic) · RAG · vector search · voice agents · MCP / agents", 1.0),
        ("Backend", "PHP / Laravel · Python · Go · REST APIs · queues · payments (40+ gateways)", 1.0),
        ("Infra", "Linux · Docker · Nginx · CI/CD · Asterisk VoIP · backups and monitoring", .92),
        ("Data", "PostgreSQL · MySQL · Redis · SQLite · vector stores", .85),
        ("Frontend", "TypeScript · React · Tailwind · RTL / Persian interfaces", .82),
        ("Desktop & mobile", "Rust · Tauri v2 · Kotlin (Android)", .74),
        ("Growing", "Rust systems work · agent orchestration", .55),
    ]
    w, rh, top = 1200, 46, 60
    h = top + rh * len(groups) + 20
    out, css = [], []
    for i, (name, detail, lvl) in enumerate(groups):
        y, d = top + i * rh, .3 + i * .18
        bw = 330 * lvl
        css.append(f".b{i}{{animation:grow 1.2s cubic-bezier(.2,.8,.2,1) {d:.2f}s backwards}}"
                   f".t{i}{{animation:fade .6s {d+.4:.2f}s backwards}}")
        out.append(f'<text x="28" y="{y+6}" class="n">{esc(name)}</text>'
                   f'<rect x="200" y="{y-8}" width="330" height="14" rx="7" class="track"/>'
                   f'<rect x="200" y="{y-8}" width="{bw:.0f}" height="14" rx="7" class="bar b{i}"/>'
                   f'<text x="556" y="{y+5}" class="dt t{i}">{esc(detail)}</text>')
    style = (f".n{{font:600 17px {SANS};fill:#eafff0}}.dt{{font:14px {MONO};fill:#9fe8b4}}"
             f".track{{fill:{DIM}}}.bar{{fill:url(#g);transform-box:fill-box;transform-origin:left}}"
             "@keyframes grow{from{transform:scaleX(0)}}@keyframes fade{from{opacity:0}}")
    inner = (f'<defs><linearGradient id="g"><stop offset="0" stop-color="#0f9d3a"/><stop offset="1" stop-color="{GREEN}"/></linearGradient></defs>'
             f'<rect width="{w}" height="{h}" rx="14" fill="{BG}" stroke="{GREEN}" stroke-opacity=".3"/>'
             f'<text x="28" y="34" class="n" style="fill:{GREEN};font-family:{MONO}">// skills.load()</text>' + "".join(out))
    write("skills.svg", svg(w, h, "".join(css) + style, inner, "Skills"))


# ---------------------------------------------------------------- pills
def pills():
    for fname, color, label, sub in [("pill-red.svg", RED, "RED PILL", "hire me · bineret.com"),
                                     ("pill-blue.svg", BLUE, "BLUE PILL", "join · t.me/Bineretweb")]:
        w, h = 380, 92
        style = (f".pl{{animation:glow 2.6s ease-in-out infinite}}@keyframes glow{{50%{{opacity:.55}}}}"
                 f".a{{font:800 20px {SANS};fill:#fff;letter-spacing:3px}}.b{{font:14px {MONO};fill:#d8e6ff}}")
        inner = (f'<defs><linearGradient id="p" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".35"/>'
                 f'<stop offset=".5" stop-color="{color}"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></linearGradient>'
                 f'<filter id="f" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="8"/></filter></defs>'
                 f'<rect x="20" y="16" width="340" height="60" rx="30" fill="{color}" class="pl" filter="url(#f)"/>'
                 f'<rect x="20" y="16" width="340" height="60" rx="30" fill="{color}"/>'
                 f'<rect x="20" y="16" width="340" height="60" rx="30" fill="url(#p)" opacity=".55"/>'
                 f'<text x="190" y="44" text-anchor="middle" class="a">{label}</text>'
                 f'<text x="190" y="64" text-anchor="middle" class="b">{sub}</text>')
        write(fname, svg(w, h, style, inner, f"{label}: {sub}"))


# ---------------------------------------------------------------- live data
def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={"Accept": "application/vnd.github+json"})
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        req.add_header("Authorization", "Bearer " + tok)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def live():
    user = api(f"/users/{USER}")
    repos, page = [], 1
    while True:
        batch = api(f"/users/{USER}/repos?per_page=100&page={page}&type=owner")
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    repos = [r for r in repos if not r["fork"]]  # archived ones keep their stars
    by = {r["name"]: r for r in repos}
    stars = sum(r["stargazers_count"] for r in repos)
    langs = len({r["language"] for r in repos if r["language"]})
    years = date.today().year - 2015
    stats_card([(str(user["public_repos"]), "public repos"), (str(stars), "stars earned"),
                (str(years) + "+", "years shipping"), (str(langs), "languages")])
    for name, pitch in FLAGSHIPS:
        r = by.get(name)
        if r:
            card(r, pitch)


def stats_card(items):
    w, h = 1200, 150
    out, css = [], []
    for i, (num, label) in enumerate(items):
        x, d = 150 + i * 300, .2 + i * .25
        css.append(f".s{i}{{animation:rise .8s cubic-bezier(.2,.8,.2,1) {d:.2f}s backwards}}")
        out.append(f'<g class="s{i}"><text x="{x}" y="88" text-anchor="middle" class="num">{esc(num)}</text>'
                   f'<text x="{x}" y="118" text-anchor="middle" class="lb">{esc(label)}</text></g>')
        if i:
            out.append(f'<line x1="{x-150}" y1="40" x2="{x-150}" y2="120" stroke="{GREEN}" stroke-opacity=".2"/>')
    style = (f".num{{font:800 48px {MONO};fill:{GREEN}}}.lb{{font:15px {SANS};fill:#9fb8a5;letter-spacing:1px}}"
             "@keyframes rise{from{opacity:0;transform:translateY(16px)}}" + "".join(css))
    inner = f'<rect width="{w}" height="{h}" rx="14" fill="{BG}" stroke="{GREEN}" stroke-opacity=".3"/>' + "".join(out)
    write("stats.svg", svg(w, h, style, inner, " · ".join(f"{n} {l}" for n, l in items)))


def wrap(text, n=46):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        if len(cur) + len(wd) + 1 > n:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    return (lines + [cur])[:2]


def card(r, pitch):
    w, h = 580, 150
    lang = r["language"] or "Markdown"
    lc = LANG_COLORS.get(lang, "#8b949e")
    name = r["name"]
    desc = "".join(f'<text x="24" y="{78 + i*21}" class="d">{esc(l)}</text>' for i, l in enumerate(wrap(pitch)))
    style = (f".t{{font:700 21px {MONO};fill:{GREEN}}}.d{{font:15px {SANS};fill:#c9d9cc}}.m{{font:14px {SANS};fill:#9fb8a5}}"
             f".st{{fill:#f5c518;transform-box:fill-box;transform-origin:center;animation:tw 3s ease-in-out infinite}}"
             "@keyframes tw{50%{transform:scale(1.25) rotate(18deg)}}"
             ".bd{animation:bd 4s linear infinite}@keyframes bd{to{stroke-dashoffset:-400}}")
    star = "M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.75.75 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25z"
    inner = (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="{BG}" stroke="{GREEN}" stroke-opacity=".25"/>'
             f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="none" stroke="{GREEN}" stroke-width="1.5" '
             f'stroke-dasharray="60 340" class="bd" pathLength="400" stroke-opacity=".8"/>'
             f'<text x="24" y="44" class="t">{esc(name)}</text>{desc}'
             f'<circle cx="30" cy="127" r="6" fill="{lc}"/><text x="44" y="132" class="m">{esc(lang)}</text>'
             f'<g transform="translate({w-110},118)"><path d="{star}" class="st"/></g>'
             f'<text x="{w-86}" y="132" class="m">{r["stargazers_count"]}</text>'
             f'<text x="{w-24}" y="44" text-anchor="end" class="m">↗</text>')
    write(f"card-{name}.svg", svg(w, h, style, inner, f"{name}: {pitch} {r['stargazers_count']} stars"))


if __name__ == "__main__":
    hero(); terminal(); timeline(); skills(); pills()
    try:
        live()
    except Exception as e:  # keep static assets even when the API is unreachable
        print("live data skipped:", e)
    print("ok", len(os.listdir(OUT)), "files")
