"""Rotate Shabber10 GitHub profile banner & badge colors across 20 LIGHT 3+ color combinations."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATS_DIR = ROOT / "github-stats"
INDEX_FILE = STATS_DIR / "theme_index.txt"
HEADER_SVG = STATS_DIR / "header.svg"
README_FILE = ROOT / "README.md"

# 20 curated LIGHT 3-color combinations (with crisp Deep Navy #0F2A43 text)
THEMES = [
    ("Coastal Breeze",     ["#E0F2FE", "#F0FDFA", "#FEF3C7"], ["#0D9488", "#0284C7", "#F59E0B"], "0D9488"),
    ("Morning Sky",        ["#DBEAFE", "#EFF6FF", "#E0E7FF"], ["#2563EB", "#4F46E5", "#38BDF8"], "2563EB"),
    ("Mint & Peach",       ["#D1FAE5", "#ECFDF5", "#FFEDD5"], ["#059669", "#10B981", "#FB923C"], "059669"),
    ("Lavender Mist",      ["#EDE9FE", "#F5F3FF", "#FCE7F3"], ["#7C3AED", "#EC4899", "#6366F1"], "7C3AED"),
    ("Rose Quartz",        ["#FFE4E6", "#FFF1F2", "#FEF3C7"], ["#E11D48", "#FB7185", "#F59E0B"], "E11D48"),
    ("Arctic Ice",         ["#CFFAFE", "#ECFEFF", "#F0F9FF"], ["#0891B2", "#06B6D4", "#3B82F6"], "0891B2"),
    ("Spring Meadow",      ["#DCFCE7", "#F0FDF4", "#FEF9C3"], ["#16A34A", "#22C55E", "#EAB308"], "16A34A"),
    ("Warm Sunset",        ["#FEF3C7", "#FFFBEB", "#FFE4E6"], ["#D97706", "#F59E0B", "#F43F5E"], "D97706"),
    ("Soft Lilac",         ["#F3E8FF", "#FAF5FF", "#E0F2FE"], ["#9333EA", "#A855F7", "#0EA5E9"], "9333EA"),
    ("Seafoam & Sand",     ["#CCFBF1", "#F0FDFA", "#FEF9C3"], ["#0D9488", "#14B8A6", "#D97706"], "0D9488"),
    ("Cotton Candy",       ["#FCE7F3", "#FDF2F8", "#DBEAFE"], ["#DB2777", "#EC4899", "#3B82F6"], "DB2777"),
    ("Lemon Sorbet",       ["#FEF9C3", "#FEFCE8", "#DCFCE7"], ["#CA8A04", "#84CC16", "#10B981"], "CA8A04"),
    ("Glacier Blue",       ["#E0E7FF", "#EEF2FF", "#CFFAFE"], ["#4F46E5", "#6366F1", "#06B6D4"], "4F46E5"),
    ("Apricot Glow",       ["#FFEDD5", "#FFF7ED", "#FEF3C7"], ["#EA580C", "#F97316", "#FBBF24"], "EA580C"),
    ("Sage Whisper",       ["#E2E8F0", "#F1F5F9", "#CCFBF1"], ["#0F766E", "#475569", "#0EA5E9"], "0F766E"),
    ("Blush & Pearl",      ["#FCE7F3", "#F8FAFC", "#E0E7FF"], ["#BE185D", "#6366F1", "#EC4899"], "BE185D"),
    ("Lagoon Daylight",    ["#A5F3FC", "#E0F2FE", "#F0FDFA"], ["#0284C7", "#0D9488", "#38BDF8"], "0284C7"),
    ("Honeydew Cream",     ["#ECFCCB", "#F7FEE7", "#FEF3C7"], ["#65A30D", "#10B981", "#F59E0B"], "65A30D"),
    ("Periwinkle Cloud",   ["#C7D2FE", "#E0E7FF", "#F5F3FF"], ["#4338CA", "#7C3AED", "#3B82F6"], "4338CA"),
    ("Coral Sunrise",      ["#FECDD3", "#FFE4E6", "#FFEDD5"], ["#E11D48", "#F97316", "#F59E0B"], "E11D48"),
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
  <!-- Light Theme {idx + 1}/20: {name} -->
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
  <rect width="900" height="200" rx="14" fill="url(#bg)" stroke="#CBD5E1" stroke-width="1" />
  <path d="M0 155 Q 225 120 450 155 T 900 145 L 900 200 L 0 200 Z" fill="{acc[0]}" fill-opacity="0.16" />
  <path d="M0 172 Q 250 145 500 172 T 900 165 L 900 200 L 0 200 Z" fill="{acc[2]}" fill-opacity="0.16" />
  <text x="450" y="92" text-anchor="middle" font-family="Segoe UI, Ubuntu, Helvetica Neue, Arial, sans-serif" font-size="42" font-weight="700" fill="#0F2A43">
    Hi there, I'm Shabber!
  </text>
  <rect x="250" y="108" width="400" height="3" rx="1.5" fill="url(#accent)" />
  <text x="450" y="138" text-anchor="middle" font-family="Segoe UI, Ubuntu, Helvetica Neue, Arial, sans-serif" font-size="17" font-weight="600" fill="#334155">
    Full-Stack &amp; Mobile Developer  •  AI/ML Enthusiast  •  Open Source Builder
  </text>
</svg>
'''
    HEADER_SVG.write_text(svg, encoding="utf-8", newline="\n")

    readme_txt = README_FILE.read_text(encoding="utf-8")
    # Use clean relative path ./github-stats/header.svg (no ?query on relative path!)
    new_header_block = f'''<div align="center">
  <img src="./github-stats/header.svg" alt="Hi there, I'm Shabber!" width="100%" />
</div>

<div align="center">

  ![Profile Views](https://komarev.com/ghpvc/?username=Shabber10&style=for-the-badge&color={badge_hex}&label=PROFILE+VIEWS)
  [![GitHub followers](https://img.shields.io/github/followers/Shabber10?style=for-the-badge&color={badge_hex}&labelColor=0F2A43&label=Followers)](https://github.com/Shabber10?tab=followers)
  [![GitHub User's stars](https://img.shields.io/github/stars/Shabber10?style=for-the-badge&color={badge_hex}&labelColor=0F2A43&label=Total%20Stars)](https://github.com/Shabber10)

</div>'''

    readme_txt = re.sub(
        r'<div align="center">.*?</div>\s*<div align="center">.*?</div>',
        new_header_block,
        readme_txt,
        count=1,
        flags=re.S,
    )
    README_FILE.write_text(readme_txt, encoding="utf-8", newline="\n")
    print(f"Rotated to LIGHT theme {idx + 1}/20: {name} (badge #{badge_hex})")


if __name__ == "__main__":
    main()
