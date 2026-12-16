"""Draw stats from public, owner-created repositories only."""
import json
import subprocess
from pathlib import Path

pages = subprocess.check_output([
    "gh", "api", "--paginate", "--slurp",
    "users/bakscodes/repos?type=owner&per_page=100"
])
repos = [r for page in json.loads(pages) for r in page
         if not r["fork"] and not r["private"] and r["size"]]
languages = {r["language"] for r in repos if r["language"]}
metrics = [(len(repos), "Public projects"),
           (sum(r["stargazers_count"] for r in repos), "Stars"),
           (sum(r["forks_count"] for r in repos), "Forks"),
           (len(languages), "Primary languages")]
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 154" width="1120" height="154">',
       '<rect width="1120" height="154" rx="22" fill="#0c162e"/>']
for i, (value, label) in enumerate(metrics):
    x = i * 280 + 140
    svg.append(f'<g text-anchor="middle" font-family="Arial,sans-serif">'
               f'<text x="{x}" y="75" font-size="50" font-weight="bold" fill="#85fdd2">{value}</text>'
               f'<text x="{x}" y="117" font-size="23" fill="#d0deff">{label}</text></g>')
    if i:
        svg.append(f'<path d="M{x-140} 36v82" stroke="#334669"/>')
Path("stats.svg").write_text("\n".join(svg + ["</svg>"]))
