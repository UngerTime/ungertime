"""Builds the profile's SVGs in Yellow Sun Software's Steel palette. Run: python tools/build.py"""
from common import SANS, PLAIN, MONO, YSS as T, REDUCED, inline_svg, write

# ---------------------------------------------------------------- hero
SX, SY = 1010, 270  # the sun's centre


def chip_row(chips, x, y):
    out = []
    for label, color in chips:
        w = len(label) * 8.3 + 44
        out.append(
            f'<g transform="translate({x:.0f},{y})">'
            f'<rect width="{w:.0f}" height="36" rx="8" fill="{T["surface_container"]}" stroke="{T["outline_variant"]}"/>'
            f'<circle cx="18" cy="18" r="5" fill="{color}"/>'
            f'<text x="{(w + 18) / 2:.0f}" y="23.5" text-anchor="middle" class="chip">{label}</text></g>'
        )
        x += w + 12
    return "".join(out)



hero = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="540" viewBox="0 0 1280 540" role="img" aria-label="Brenton Unger. Sr. Manager, Architecture and Solutions, and founder of Yellow Sun Software, building Orbit with a team of AI agents. AI-first by design, AI-native by default. 25+ years building enterprise software and the teams behind it, across Azure and AWS.">
<defs>
  <radialGradient id="glow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{T["sun"]}" stop-opacity=".55"/>
    <stop offset=".45" stop-color="{T["sun"]}" stop-opacity=".12"/>
    <stop offset="1" stop-color="{T["sun"]}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="wash" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{T["steel"]}" stop-opacity=".28"/>
    <stop offset=".6" stop-color="{T["steel"]}" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="card"><rect width="1280" height="540" rx="28"/></clipPath>
  <style>
    .spin{{transform-origin:{SX}px {SY}px;animation:spin 90s linear infinite}}
    @keyframes spin{{to{{transform:rotate(360deg)}}}}
    .breathe{{transform-origin:{SX}px {SY}px;animation:breathe 6s ease-in-out infinite}}
    @keyframes breathe{{50%{{transform:scale(1.08);opacity:.8}}}}
    .label{{font:600 15px {MONO};fill:{T["sun"]};letter-spacing:3px}}
    .name{{font:800 84px {SANS};fill:{T["on_surface"]};letter-spacing:-2px}}
    .sub{{font:500 23px {PLAIN};fill:{T["on_surface_variant"]}}}
    .sub .hi{{fill:{T["primary"]};font-weight:700}}
    .sub .sun{{fill:{T["sun"]};font-weight:700}}
    .sum{{font:500 18px {PLAIN};fill:{T["outline"]}}}
    .sum tspan{{fill:{T["on_surface_variant"]};font-weight:700}}
    .chip{{font:600 15px {PLAIN};fill:{T["on_surface"]}}}
    .bar{{transform-box:fill-box;transform-origin:left;animation:bar 1.4s cubic-bezier(.2,.8,.2,1) both .3s}}
    @keyframes bar{{from{{transform:scaleX(0)}}}}
    {REDUCED}
  </style>
</defs>
<g clip-path="url(#card)">
  <rect width="1280" height="540" fill="{T["surface_lowest"]}"/>
  <rect width="1280" height="540" fill="url(#wash)"/>
  <circle class="breathe" cx="{SX}" cy="{SY}" r="280" fill="url(#glow)"/>

  <g class="spin">{inline_svg("mark-on-dark.svg", SX - 140, SY - 140, height=280, prefix="sun")}</g>

  {inline_svg("yellow-sun-software-on-dark.svg", 72, 44, height=70, prefix="lock")}
  <text x="80" y="172" class="label">SR. MANAGER, ARCHITECTURE &amp; SOLUTIONS · FOUNDER</text>
  <text x="76" y="256" class="name">Brenton Unger</text>
  <rect class="bar" x="80" y="276" width="132" height="6" rx="3" fill="{T["sun"]}"/>
  <text x="80" y="330" class="sub">Building <tspan class="hi">Orbit</tspan> with a team of AI agents.</text>
  <text x="80" y="362" class="sub">AI-first by design. <tspan class="sun">AI-native</tspan> by default.</text>
  <text x="80" y="414" class="sum"><tspan>25+ years</tspan> building enterprise software and the teams behind it, across <tspan>Azure</tspan> and <tspan>AWS</tspan>.</text>
  {chip_row([(".NET 10 · C# 14", T["primary"]), ("Azure + AWS", T["sun"]), ("Agentic patterns", T["success"]), ("MCP · OAuth for agents", T["error"])], 80, 452)}
</g>
<rect x=".5" y=".5" width="1279" height="539" rx="28" fill="none" stroke="{T["outline_variant"]}"/>
</svg>
'''
write("hero.svg", hero)

# ---------------------------------------------------------------- orbit panel
CX, CY = 905, 282
inner = f"M{CX - 170},{CY} a170,95 0 1,0 340,0 a170,95 0 1,0 -340,0"
outer = f"M{CX - 265},{CY} a265,160 0 1,0 530,0 a265,160 0 1,0 -530,0"


def satellites(labels, path, dur, color):
    out = []
    n = len(labels)
    for i, label in enumerate(labels):
        w = len(label) * 8.1 + 26
        out.append(
            f'<g><circle r="6" fill="{color}"/>'
            f'<rect x="{-w / 2:.0f}" y="-44" width="{w:.0f}" height="28" rx="14" fill="{T["surface_container"]}" stroke="{T["outline_variant"]}"/>'
            f'<line y1="-16" y2="-6" stroke="{color}" stroke-opacity=".6"/>'
            f'<text y="-25" text-anchor="middle" class="sat">{label}</text>'
            f'<animateMotion dur="{dur}s" begin="-{dur * i / n:.2f}s" repeatCount="indefinite" path="{path}"/></g>'
        )
    return "".join(out)


bullets = [
    "Multi-tenant SaaS · web + phone · realtime",
    "Ray, the in-app assistant, on 24 MCP tools",
    "Tools generated from the OpenAPI catalog",
    "Hub-and-spoke agents; people decide forks",
]
bullet_svg = "".join(
    f'<circle cx="66" cy="{318 + i * 36}" r="4" fill="{T["sun"]}"/><text x="82" y="{324 + i * 36}" class="li">{b}</text>'
    for i, b in enumerate(bullets)
)

orbit = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="520" viewBox="0 0 1280 520" role="img" aria-label="Now building Orbit at Yellow Sun Software: at take-orbit.com: a .NET 10 API with Vue, Flutter, Ray AI, Postgres, Service Bus, SignalR, OpenIddict, an MCP server and Bicep on Azure.">
<defs>
  <radialGradient id="core" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{T["sun"]}" stop-opacity=".35"/><stop offset="1" stop-color="{T["sun"]}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="card"><rect width="1280" height="520" rx="28"/></clipPath>
  <style>
    .label{{font:600 14px {MONO};fill:{T["sun"]};letter-spacing:3px}}
    .h{{font:800 36px {SANS};fill:{T["on_surface"]};letter-spacing:-.8px}}
    .li{{font:500 18px {PLAIN};fill:{T["on_surface_variant"]}}}
    .sat{{font:600 13.5px {MONO};fill:{T["on_surface"]}}}
    .url{{font:700 16px {MONO};fill:{T["primary"]};letter-spacing:1px}}
    .pulse{{transform-origin:{CX}px {CY}px;animation:pulse 4s ease-in-out infinite}}
    @keyframes pulse{{50%{{transform:scale(1.15);opacity:.6}}}}
    {REDUCED}
  </style>
</defs>
<g clip-path="url(#card)">
  <rect width="1280" height="520" fill="{T["surface"]}"/>
  {inline_svg("orbit-logo-on-dark.svg", 60, 64, height=52, prefix="orb")}
  <text x="62" y="166" class="label">NOW BUILDING · YELLOW SUN SOFTWARE</text>
  <text x="60" y="218" class="h">A CRM for small businesses,</text>
  <text x="60" y="262" class="h">built with a team of agents.</text>
  {bullet_svg}
  <text x="62" y="482" class="url">take-orbit.com →</text>

  <circle class="pulse" cx="{CX}" cy="{CY}" r="120" fill="url(#core)"/>
  <path d="{outer}" fill="none" stroke="{T["outline"]}" stroke-opacity=".4" stroke-dasharray="3 9" stroke-linecap="round"/>
  <path d="{inner}" fill="none" stroke="{T["primary"]}" stroke-opacity=".55" stroke-width="2"/>
  <circle cx="{CX}" cy="{CY}" r="74" fill="{T["surface"]}"/>
  {inline_svg("orbit-mark-on-dark.svg", CX - 70, CY - 70, height=140, prefix="om")}
  {satellites(["Web · Vue 3", "Phone · Flutter", "Ray · AI"], inner, 42, T["primary"])}
  {satellites(["Postgres", "Service Bus", "SignalR", "OpenIddict", "MCP server", "Bicep → Azure"], outer, 90, T["sun"])}
</g>
<rect x=".5" y=".5" width="1279" height="519" rx="28" fill="none" stroke="{T["outline_variant"]}"/>
</svg>
'''
write("orbit.svg", orbit)

# ---------------------------------------------------------------- role cards
def icon(kind, color):
    s = f'stroke="{color}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "architect":
        return f'<g {s}><path d="M20 4 L36 12 L20 20 L4 12Z"/><path d="M4 20 L20 28 L36 20"/><path d="M4 28 L20 36 L36 28"/></g>'
    if kind == "leader":
        return (f'<g {s}><circle cx="20" cy="12" r="6"/><path d="M9 34c0-7 5-11 11-11s11 4 11 11"/>'
                f'<circle cx="6" cy="16" r="3.5"/><circle cx="34" cy="16" r="3.5"/></g>')
    if kind == "ai":
        return (f'<path {s} d="M20 2 C22 14 26 18 38 20 C26 22 22 26 20 38 C18 26 14 22 2 20 C14 18 18 14 20 2Z"/>'
                f'<circle cx="35" cy="5" r="2.6" fill="{color}"/>')
    return f'<path {s} d="M3 34 L15 22 L23 29 L37 9 M26 9 H37 V20"/>'


cards = [
    ("01", "Architect", T["primary"], "architect",
     [".NET 10 at the core.", "Multi-cloud: Azure + AWS.", "Systems that scale &amp; stay up."]),
    ("02", "Leader", T["success"], "leader",
     ["Sr. Manager, Architecture", "&amp; Solutions. Teams trusted", "to own what they build."]),
    ("03", "AI Engineer", T["error"], "ai",
     ["Agentic patterns, MCP tools,", "evals and guardrails.", "People decide every fork."]),
    ("04", "Founder", T["sun"], "founder",
     ["Yellow Sun Software.", "Building Orbit, a CRM for", "small businesses."]),
]
card_svg = []
for i, (num, title, color, kind, lines) in enumerate(cards):
    x = 10 + i * 318
    body = "".join(f'<text x="26" y="{168 + j * 25}" class="cb">{l}</text>' for j, l in enumerate(lines))
    card_svg.append(f'''
  <g transform="translate({x},10)"><g class="card" style="animation-delay:{i * .12:.2f}s">
    <rect width="306" height="250" rx="20" fill="{T["surface_low"]}" stroke="{T["outline_variant"]}"/>
    <rect x="26" y="0" width="254" height="3" rx="1.5" fill="{color}"/>
    <rect x="26" y="0" width="70" height="3" rx="1.5" fill="#fff" class="shine" style="animation-delay:{i * .9:.1f}s"/>
    <rect x="26" y="28" width="56" height="56" rx="16" fill="{color}" fill-opacity=".12"/>
    <g transform="translate(34,36)">{icon(kind, color)}</g>
    <text x="280" y="52" text-anchor="end" class="cn">{num}</text>
    <text x="26" y="130" class="ct">{title}</text>
    {body}
  </g></g>''')

roles = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="270" viewBox="0 0 1280 270" role="img" aria-label="Architect, Leader, AI Engineer, Founder">
<defs><style>
  .card{{animation:rise .9s cubic-bezier(.2,.8,.2,1) both}}
  @keyframes rise{{from{{opacity:0;transform:translateY(14px)}}}}
  .ct{{font:800 30px {SANS};fill:{T["on_surface"]};letter-spacing:-.5px}}
  .cb{{font:500 16.5px {PLAIN};fill:{T["on_surface_variant"]}}}
  .cn{{font:700 14px {MONO};fill:{T["outline"]};letter-spacing:2px}}
  .shine{{animation:shine 4.5s ease-in-out infinite}}
  @keyframes shine{{0%{{transform:translateX(0);opacity:0}}15%{{opacity:.85}}60%,100%{{transform:translateX(184px);opacity:0}}}}
  {REDUCED}
</style></defs>
{"".join(card_svg)}
</svg>
'''
write("roles.svg", roles)

# ---------------------------------------------------------------- toolbox
import json, os
from common import BRAND

mdi = json.load(open(os.path.join(BRAND, "mdi-icons.json"), encoding="utf-8"))


def glyph(name, x, y, size, color):
    s = size / mdi["upm"]
    return (f'<path transform="matrix({s:.5f},0,0,{-s:.5f},{x:.1f},{y + mdi["ascent"] * s:.1f})" '
            f'd="{mdi["icons"][name]}" fill="{color}"/>')


tools = [
    ("language-csharp", "C#", "language", "#b48cf2"),
    ("dot-net", ".NET 10", "the core", "#9d8cff"),
    ("microsoft-azure", "Azure", "cloud", "#4fb0ff"),
    ("aws", "AWS", "cloud", "#ff9900"),
    ("elephant", "PostgreSQL", "data", "#7fb2e5"),
    ("docker", "Docker", "containers", "#2f9bef"),
    ("github", "GitHub Actions", "CI/CD", T["on_surface"]),
    ("language-typescript", "TypeScript", "language", "#5aa2f0"),
    ("vuejs", "Vue 3", "web · Vuetify", "#42b883"),
    ("cellphone", "Flutter", "mobile", "#54c5f8"),
    ("language-python", "Python", "AI &amp; scripts", T["sun"]),
    ("microsoft-visual-studio-code", "VS Code", "editor", "#3aa8f2"),
]
TW, TH, GAP, GX, GY = 180, 150, 16, 60, 150
tile_svg = []
for i, (icon_name, label, sub, color) in enumerate(tools):
    x = GX + (i % 6) * (TW + GAP)
    y = GY + (i // 6) * (TH + GAP)
    tile_svg.append(f'''
  <g transform="translate({x},{y})"><g class="tile" style="animation-delay:{i * .05:.2f}s">
    <rect width="{TW}" height="{TH}" rx="16" fill="{T["surface_low"]}" stroke="{T["outline_variant"]}"/>
    <rect x="{TW / 2 - 32}" y="18" width="64" height="64" rx="18" fill="{color}" fill-opacity=".13"/>
    {glyph(icon_name, TW / 2 - 20, 30, 40, color)}
    <text x="{TW / 2}" y="110" text-anchor="middle" class="tl">{label}</text>
    <text x="{TW / 2}" y="131" text-anchor="middle" class="ts">{sub}</text>
  </g></g>''')

platform = [
    ("MCP", T["error"]), ("Microsoft.Extensions.AI", T["primary"]), ("Azure AI Foundry", T["primary"]),
    ("Ollama", T["success"]), ("Claude Code", T["error"]), ("OpenIddict", T["sun"]), ("SignalR", T["primary"]),
    ("Service Bus", T["primary"]), ("Bicep", T["sun"]), ("OpenTelemetry", T["success"]),
]
chips, cx, cy = [], GX, 528
for label, color in platform:
    w = len(label) * 8.3 + 44
    if cx + w > 1220:
        cx, cy = GX, cy + 48
    chips.append(
        f'<g transform="translate({cx:.0f},{cy})">'
        f'<rect width="{w:.0f}" height="36" rx="8" fill="{T["surface_container"]}" stroke="{T["outline_variant"]}"/>'
        f'<circle cx="18" cy="18" r="5" fill="{color}"/>'
        f'<text x="{(w + 18) / 2:.0f}" y="23.5" text-anchor="middle" class="chip">{label}</text></g>'
    )
    cx += w + 12
TBH = cy + 36 + 52

toolbox = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="{TBH}" viewBox="0 0 1280 {TBH}" role="img" aria-label="Toolbox: C#, .NET 10, Azure, AWS, PostgreSQL, Docker, GitHub Actions, TypeScript, Vue 3, Flutter, Python, VS Code. AI and platform: MCP, Microsoft.Extensions.AI, Azure AI Foundry, Ollama, Claude Code, OpenIddict, SignalR, Service Bus, Bicep, OpenTelemetry.">
<defs>
  <clipPath id="card"><rect width="1280" height="{TBH}" rx="28"/></clipPath>
  <style>
    .label{{font:600 14px {MONO};fill:{T["sun"]};letter-spacing:3px}}
    .h{{font:800 36px {SANS};fill:{T["on_surface"]};letter-spacing:-.8px}}
    .tl{{font:700 17px {PLAIN};fill:{T["on_surface"]}}}
    .ts{{font:500 12.5px {MONO};fill:{T["outline"]}}}
    .chip{{font:600 15px {PLAIN};fill:{T["on_surface"]}}}
    .tile{{animation:rise .8s cubic-bezier(.2,.8,.2,1) both}}
    @keyframes rise{{from{{opacity:0;transform:translateY(12px)}}}}
    {REDUCED}
  </style>
</defs>
<g clip-path="url(#card)">
  <rect width="1280" height="{TBH}" fill="{T["surface"]}"/>
  <text x="62" y="70" class="label">TOOLBOX</text>
  <text x="60" y="118" class="h">What I build with.</text>
  {"".join(tile_svg)}
  <text x="62" y="508" class="label">AI &amp; PLATFORM</text>
  {"".join(chips)}
</g>
<rect x=".5" y=".5" width="1279" height="{TBH - 1}" rx="28" fill="none" stroke="{T["outline_variant"]}"/>
</svg>
'''
write("toolbox.svg", toolbox)

# ---------------------------------------------------------------- footer
footer = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="240" viewBox="0 0 1280 240" role="img" aria-label="Output, not activity. Yellow Sun Software.">
<defs>
  <radialGradient id="g" cx=".5" cy="1" r=".6">
    <stop offset="0" stop-color="{T["sun"]}" stop-opacity=".45"/><stop offset="1" stop-color="{T["sun"]}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="card"><rect width="1280" height="240" rx="28"/></clipPath>
  <style>
    .spin{{transform-origin:640px 268px;animation:spin 80s linear infinite}}
    @keyframes spin{{to{{transform:rotate(360deg)}}}}
    .big{{font:800 46px {SANS};fill:{T["on_surface"]};letter-spacing:-1px}}
    .sub{{font:600 15px {MONO};fill:{T["sun"]};letter-spacing:3px}}
    {REDUCED}
  </style>
</defs>
<g clip-path="url(#card)">
  <rect width="1280" height="240" fill="{T["surface_lowest"]}"/>
  <rect width="1280" height="240" fill="url(#g)"/>
  <g class="spin" opacity=".9">{inline_svg("mark-on-dark.svg", 500, 128, height=280, prefix="fs")}</g>
  <text x="640" y="82" text-anchor="middle" class="big">Output, not activity.</text>
  <text x="640" y="118" text-anchor="middle" class="sub">YELLOW SUN SOFTWARE · PACIFIC NORTHWEST</text>
</g>
<rect x=".5" y=".5" width="1279" height="239" rx="28" fill="none" stroke="{T["outline_variant"]}"/>
</svg>
'''
write("footer.svg", footer)
