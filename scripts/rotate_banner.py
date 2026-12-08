"""Rotate Shabber10 GitHub profile banner & badge colors across 20 curated 3+ color combinations."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATS_DIR = ROOT / "github-stats"
INDEX_FILE = STATS_DIR / "theme_index.txt"
HEADER_SVG = STATS_DIR / "header.svg"
README_FILE = ROOT / "README.md"

# 20 curated 3-color+ combinations designed for GitHub Dark (#0D1117)
THEMES = [
    ("Oceanic Teal",       ["#0F2A43", "#0B4F6C", "#0D9488"], ["#2DD4BF", "#38BDF8", "#FDE68A"], "0D9488"),
    ("Midnight Indigo",    ["#0F172A", "#1E1B4B", "#312E81"], ["#38BDF8", "#818CF8", "#C084FC"], "6E40C9"),
    ("Emerald Aurora",     ["#064E3B", "#047857", "#0F766E"], ["#34D399", "#2DD4BF", "#A7F3D0"], "10B981"),
    ("Sunset Horizon",     ["#1E1B4B", "#7C2D12", "#B45309"], ["#F97316", "#F59E0B", "#FDE68A"], "D97706"),
    ("Cyber Neon",         ["#090D16", "#1E293B", "#0F172A"], ["#06B6D4", "#3B82F6", "#EC4899"], "06B6D4"),
    ("Crimson Ember",      ["#1F1218", "#7F1D1D", "#991B1B"], ["#F87171", "#FB923C", "#FBBF24"], "DC2626"),
    ("Deep Space",         ["#030712", "#111827", "#1E293B"], ["#60A5FA", "#A78BFA", "#F472B6"], "3B82F6"),
    ("Forest Pine",        ["#052E16", "#14532D", "#166534"], ["#4ADE80", "#22D3EE", "#A3E635"], "16A34A"),
    ("Royal Amethyst",     ["#1E1035", "#4C1D95", "#6D28D9"], ["#C084FC", "#E879F9", "#38BDF8"], "7C3AED"),
    ("Arctic Glacier",     ["#0C4A6E", "#0369A1", "#0284C7"], ["#7DD3FC", "#E0F2FE", "#2DD4BF"], "0284C7"),
    ("Volcanic Ash",       ["#18181B", "#27272A", "#3F3F46"], ["#F59E0B", "#EF4444", "#F97316"], "EA580C"),
    ("Rose Gold Dusk",     ["#2E1065", "#831843", "#9D174D"], ["#F472B6", "#FB7185", "#FDE047"], "DB2777"),
    ("Cobalt Steel",       ["#0F172A", "#1E3A8A", "#1D4ED8"], ["#60A5FA", "#38BDF8", "#93C5FD"], "2563EB"),
    ("Jade & Gold",        ["#022C22", "#065F46", "#047857"], ["#10B981", "#FBBF24", "#FDE68A"], "059669"),
    ("Solar Flare",        ["#1C1917", "#78350F", "#9A3412"], ["#FACC15", "#FB923C", "#F87171"], "CA8A04"),
    ("Nordic Frost",       ["#1E293B", "#334155", "#0F766E"], ["#5EEAD4", "#93C5FD", "#CBD5E1"], "0F766E"),
    ("Synthwave 84",       ["#1A103D", "#4A1D96", "#86198F"], ["#F43F5E", "#D946EF", "#22D3EE"], "C026D3"),
    ("Tropical Lagoon",    ["#042F2E", "#115E59", "#0369A1"], ["#2DD4BF", "#38BDF8", "#FDE047"], "0D9488"),
    ("Obsidian & Amber",   ["#09090B", "#18181B", "#451A03"], ["#F59E0B", "#FBBF24", "#38BDF8"], "D97706"),
    ("Coral Reef",         ["#0F2A43", "#155E75", "#0E7490"], ["#FB7185", "#2DD4BF", "#FDE68A"], "0891B2"),
]


def main() -> None:
    STATS_DIR.mkdir(parents=True, exist_ok=True)
    idx = 0
    if INDEX_FILE.is_file():
        try:
            idx = (int(INDEX_FILE.read_text(encoding="utf-8").strip()) + 1) % len(THEMES)
        except ValueError:
            idx = 0

    name, bg, acc, badge_hex = THEMES[idx]
    INDEX_FILE.write_text(str(idx), encoding="utf-8", newline="\n")

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="200" viewBox="0 0 900 200" fill="none">
  <!-- Theme {idx + 1}/20: {name} -->
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg[0]}" />
      <stop offset="50%" stop-color="{bg[1]}" />
      <stop offset="100%" stop-color="{bg[2]}" />
    </linearGradient>
    <linearGradient id="accent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{acc[0]}" />
      <stop offset="50%" stop-color="{acc[1]}" />
      <stop offset="100%" stop-color="{acc[2]}" />
    </linearGradient>
  </defs>
  <rect width="900" height="200" rx="14" fill="url(#bg)" />
  <path d="M0 155 Q 225 120 450 155 T 900 145 L 900 200 L 0 200 Z" fill="{acc[0]}" fill-opacity="0.16" />
  <path d="M0 172 Q 250 145 500 172 T 900 165 L 900 200 L 0 200 Z" fill="{acc[2]}" fill-opacity="0.13" />
  <text x="450" y="92" text-anchor="middle" font-family="Segoe UI, Ubuntu, Helvetica Neue, Arial, sans-serif" font-size="42" font-weight="700" fill="#F8FAFC">
    Hi there, I'm Shabber!
  </text>
  <rect x="250" y="108" width="400" height="3" rx="1.5" fill="url(#accent)" />
  <text x="450" y="138" text-anchor="middle" font-family="Segoe UI, Ubuntu, Helvetica Neue, Arial, sans-serif" font-size="17" font-weight="500" fill="#E2E8F0">
    Full-Stack &amp; Mobile Developer  •  AI/ML Enthusiast  •  Open Source Builder
  </text>
</svg>
'''
    HEADER_SVG.write_text(svg, encoding="utf-8", newline="\n")

    readme_txt = README_FILE.read_text(encoding="utf-8")
    # Point header image to local SVG with cache-busting query & update badge colors
    new_header_block = f'''<div align="center">
  <img src="./github-stats/header.svg?theme={idx + 1}" alt="Hi there, I'm Shabber!" width="100%" />
</div>

<div align="center">

  ![Profile Views](https://komarev.com/ghpvc/?username=Shabber10&style=for-the-badge&color={badge_hex}&label=PROFILE+VIEWS)
  [![GitHub followers](https://img.shields.io/github/followers/Shabber10?style=for-the-badge&color={badge_hex}&labelColor=0D1117&label=Followers)](https://github.com/Shabber10?tab=followers)
  [![GitHub User's stars](https://img.shields.io/github/stars/Shabber10?style=for-the-badge&color={badge_hex}&labelColor=0D1117&label=Total%20Stars)](https://github.com/Shabber10)

</div>'''

    readme_txt = re.sub(
        r'<div align="center">.*?</div>\s*<div align="center">.*?</div>',
        new_header_block,
        readme_txt,
        count=1,
        flags=re.S,
    )
    README_FILE.write_text(readme_txt, encoding="utf-8", newline="\n")
    print(f"Rotated to theme {idx + 1}/20: {name} (badge #{badge_hex})")


if __name__ == "__main__":
    main()
