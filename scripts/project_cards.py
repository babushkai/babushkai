"""Generate theme-aware SVG project cards for the profile README.

Run: python3 scripts/project_cards.py  -> writes images/projects/<name>.svg
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent / "images" / "projects"

PROJECTS = [
    ("shaltaiboltai", "Agentic coding · TUI", "Rust", "#dea584",
     ["Multi-provider agentic coding TUI for", "Anthropic, OpenAI and Ollama — in Rust."]),
    ("neuralnetwork", "Research · Notebooks", "Jupyter", "#da5b0b",
     ["83 years of neural networks in 69 runnable", "notebooks, from 1943 to frontier LLMs."]),
    ("internal-developer-platform", "Platform engineering", "Python", "#3572a5",
     ["Open Service Broker, Envoy xDS control", "plane and a Rust auth service."]),
    ("lofi-night", "macOS · Menu bar", "Swift", "#f05138",
     ["Animated lo-fi Tokyo-night wallpapers.", "Native, private, battery-friendly."]),
    ("system-design-patterns", "Distributed systems", "Python", "#3572a5",
     ["System design patterns, documented", "with runnable code examples."]),
    ("claude-code-config", "Developer tooling", "Shell", "#89e051",
     ["Production-ready Claude Code defaults:", "hooks, skills, rules, permissions, MCP."]),
]

W, H = 420, 176

# Darker text shades for light mode where the language colour is too pale to read.
INK = {"#dea584": "#a0582a", "#89e051": "#3d7a1c"}

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">
  <title>{title}</title>
  <style>
    .bg-a{{stop-color:#ffffff}} .bg-b{{stop-color:#f6f8fa}}
    .frame{{stroke:#d1d9e0}}
    .title{{fill:#1f2328}} .body{{fill:#59636e}} .eyebrow{{fill:{accent}}}
    .eyebrow{{fill:{ink}}}
    .meta{{fill:#59636e}} .num{{fill:#1f2328;opacity:.06}}
    @media (prefers-color-scheme: dark) {{
      .bg-a{{stop-color:#161b22}} .bg-b{{stop-color:#0d1117}}
      .frame{{stroke:#30363d}}
      .title{{fill:#e6edf3}} .body{{fill:#9198a1}}
      .eyebrow{{fill:{accent}}}
      .meta{{fill:#9198a1}} .num{{fill:#ffffff;opacity:.05}}
    }}
    text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}}
  </style>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" class="bg-a"/><stop offset="1" class="bg-b"/>
    </linearGradient>
    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{accent}"/>
      <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="glow" cx="1" cy="0" r="1">
      <stop offset="0" stop-color="{accent}" stop-opacity=".16"/>
      <stop offset=".6" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="clip"><rect x=".5" y=".5" width="{w1}" height="{h1}" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#clip)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#glow)"/>
    <rect x="0" y="0" width="{W}" height="3" fill="url(#bar)"/>
    <text x="{numx}" y="{numy}" text-anchor="end" font-size="96" font-weight="800" class="num">{num}</text>
  </g>
  <rect x=".5" y=".5" width="{w1}" height="{h1}" rx="14" fill="none" class="frame"/>
  <text x="26" y="40" font-size="11" font-weight="600" letter-spacing="1.6" class="eyebrow">{eyebrow}</text>
  <text x="26" y="72" font-size="22" font-weight="700" letter-spacing="-.3" class="title">{title}</text>
  <text x="26" y="102" font-size="13.5" class="body">{l1}</text>
  <text x="26" y="122" font-size="13.5" class="body">{l2}</text>
  <circle cx="31" cy="150" r="5" fill="{accent}"/>
  <text x="43" y="154.5" font-size="12" class="meta">{lang}</text>
  <text x="{arrowx}" y="154.5" text-anchor="end" font-size="12" font-weight="600" class="eyebrow">View project →</text>
</svg>
"""

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for i, (name, eyebrow, lang, accent, (l1, l2)) in enumerate(PROJECTS, 1):
        svg = TEMPLATE.format(
            W=W, H=H, w1=W - 1, h1=H - 1, accent=accent, ink=INK.get(accent, accent),
            title=escape(name), eyebrow=escape(eyebrow.upper()),
            l1=escape(l1), l2=escape(l2), lang=escape(lang),
            num=f"{i:02d}", numx=W - 18, numy=H - 18, arrowx=W - 26,
        )
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    print("\n".join(
        f'<a href="https://github.com/babushkai/{p[0]}"><img src="images/projects/{p[0]}.svg" width="49%" alt="{p[0]}" /></a>'
        for p in PROJECTS))

if __name__ == "__main__":
    main()
