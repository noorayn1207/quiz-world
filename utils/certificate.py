"""Generate a downloadable PDF-like certificate as an SVG/HTML string."""
from datetime import datetime

CATEGORY_COLORS = {
    "General Knowledge": ("#1a73e8", "#e8f0fe"),
    "Funny Riddles":     ("#f9a825", "#fffde7"),
    "Simple Subject Knowledge": ("#2e7d32", "#e8f5e9"),
}

def generate_certificate_html(name: str, category: str, score: float, difficulty: str) -> str:
    date_str = datetime.now().strftime("%B %d, %Y")
    primary, light = CATEGORY_COLORS.get(category, ("#6a1b9a", "#f3e5f5"))
    grade = "Distinction" if score >= 90 else "Merit" if score >= 70 else "Pass"

    html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Lato:wght@300;400;700&display=swap');
  body {{ margin: 0; background: #f0f0f0; display: flex; align-items: center; justify-content: center; min-height: 100vh; }}
  .cert {{
    width: 800px; padding: 60px;
    background: white;
    border: 12px solid {primary};
    box-shadow: 0 0 0 4px {light}, 0 20px 60px rgba(0,0,0,0.2);
    text-align: center;
    font-family: 'Lato', sans-serif;
    position: relative;
  }}
  .corner {{
    width: 60px; height: 60px;
    background: {primary};
    position: absolute;
  }}
  .tl {{ top: 8px; left: 8px; }}
  .tr {{ top: 8px; right: 8px; }}
  .bl {{ bottom: 8px; left: 8px; }}
  .br {{ bottom: 8px; right: 8px; }}
  .logo {{ font-size: 28px; font-weight: 700; color: {primary}; letter-spacing: 4px; margin-bottom: 8px; }}
  .subtitle {{ color: #888; font-size: 13px; letter-spacing: 3px; text-transform: uppercase; margin-bottom: 40px; }}
  .certifies {{ color: #555; font-size: 16px; margin: 0; }}
  .name {{ font-family: 'Playfair Display', serif; font-size: 48px; color: #222; margin: 16px 0; }}
  .desc {{ color: #555; font-size: 16px; line-height: 1.8; margin: 20px 0; }}
  .score-box {{
    display: inline-block;
    background: {light};
    border: 2px solid {primary};
    border-radius: 16px;
    padding: 16px 40px;
    margin: 24px 0;
  }}
  .score-num {{ font-size: 52px; font-weight: 700; color: {primary}; line-height: 1; }}
  .score-label {{ font-size: 13px; color: #888; letter-spacing: 2px; }}
  .grade {{ font-size: 20px; font-weight: 700; color: {primary}; margin: 8px 0; }}
  .meta {{ color: #aaa; font-size: 13px; margin-top: 32px; border-top: 1px solid #eee; padding-top: 20px; }}
  .seal {{
    width: 80px; height: 80px;
    background: {primary};
    border-radius: 50%;
    display: inline-flex; align-items: center; justify-content: center;
    color: white; font-size: 28px; margin: 20px 0;
    box-shadow: 0 4px 20px {primary}88;
  }}
</style>
</head>
<body>
<div class="cert">
  <div class="corner tl"></div>
  <div class="corner tr"></div>
  <div class="corner bl"></div>
  <div class="corner br"></div>
  <div class="logo">🌍 QUIZ WORLD</div>
  <div class="subtitle">Certificate of Achievement</div>
  <div class="seal">🏆</div>
  <p class="certifies">This certifies that</p>
  <div class="name">{name}</div>
  <p class="desc">
    has successfully completed the <strong>{category}</strong> quiz<br>
    at <strong>{difficulty.capitalize()}</strong> difficulty level
  </p>
  <div class="score-box">
    <div class="score-num">{score:.0f}%</div>
    <div class="score-label">FINAL SCORE</div>
  </div>
  <div class="grade">Grade: {grade}</div>
  <div class="meta">
    Issued by Quiz World &nbsp;|&nbsp; {date_str}<br>
    <em>"Knowledge is the greatest treasure"</em>
  </div>
</div>
</body>
</html>
"""
    return html
