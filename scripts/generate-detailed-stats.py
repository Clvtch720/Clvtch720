import json
import os
import urllib.request
from datetime import datetime, timedelta, timezone

USERNAME = "Clvtch720"
TOKEN = os.environ["GITHUB_TOKEN"]
HEADERS = {"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json", "User-Agent": "profile-stats-generator"}


def get_json(url, *, body=None):
    data = None if body is None else json.dumps(body).encode()
    request = urllib.request.Request(url, data=data, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode())


now = datetime.now(timezone.utc)
period_start = (now - timedelta(days=365)).isoformat()
query = """
query($username: String!, $from: DateTime!, $after: String) {
  user(login: $username) {
    repositories(first: 100, after: $after, ownerAffiliations: OWNER, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name }
          }
        }
      }
      pageInfo {
        endCursor
        hasNextPage
      }
    }
    contributionsCollection(from: $from) {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalRepositoriesWithContributedCommits
    }
  }
}
"""
repositories = []
user = None
cursor = None
while True:
    body = {
        "query": query,
        "variables": {"username": USERNAME, "from": period_start, "after": cursor},
    }
    result = get_json("https://api.github.com/graphql", body=body)
    if "errors" in result:
        raise RuntimeError(result["errors"])
    page_user = result["data"]["user"]
    if page_user is None:
        raise RuntimeError(f"GitHub user not found: {USERNAME}")
    if user is None:
        user = page_user
    connection = page_user["repositories"]
    repositories.extend(connection["nodes"])
    if not connection["pageInfo"]["hasNextPage"]:
        break
    cursor = connection["pageInfo"]["endCursor"]

collection = user["contributionsCollection"]
calendar = collection["contributionCalendar"]
days = [day for week in calendar["weeks"] for day in week["contributionDays"]]

star_count = sum(repository["stargazerCount"] for repository in repositories)
language_totals = {}
for repository in repositories:
    for edge in repository["languages"]["edges"]:
        language = edge["node"]["name"]
        language_totals[language] = language_totals.get(language, 0) + edge["size"]

current_week = sum(day["contributionCount"] for day in days[-7:])
previous_days = days[-14:-7]
previous_week = sum(day["contributionCount"] for day in previous_days)
trend = current_week - previous_week
if trend > 0:
    trend_text = f"+{trend}"
elif trend < 0:
    trend_text = str(trend)
else:
    trend_text = "0"

active_days = [day for day in days if day["contributionCount"] > 0]
average = calendar["totalContributions"] / max(len(days), 1)
active_day = max(days, key=lambda day: day["contributionCount"])["date"]
try:
    active_day = datetime.strptime(active_day, "%Y-%m-%d").strftime("%A")
except ValueError:
    active_day = "—"

streak = 0
for day in reversed(days):
    if day["contributionCount"] > 0:
        streak += 1
    else:
        break

contributions = calendar["totalContributions"]
if contributions >= 1000:
    grade = "A+"
elif contributions >= 500:
    grade = "A"
elif contributions >= 250:
    grade = "B+"
elif contributions >= 100:
    grade = "B"
else:
    grade = "C"


def text(value):
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

rows = [
    ("Stars across public repos", star_count),
    ("Public repositories", user["repositories"]["totalCount"]),
    ("Commits (12 mo)", collection["totalCommitContributions"]),
    ("Pull requests (12 mo)", collection["totalPullRequestContributions"]),
    ("Issues (12 mo)", collection["totalIssueContributions"]),
    ("Contributions (12 mo)", calendar["totalContributions"]),
]

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="520" height="190" viewBox="0 0 520 190" role="img" aria-label="Public GitHub statistics for {USERNAME}; contribution totals cover the past 12 months">
  <rect width="520" height="190" rx="10" fill="#0B1220" stroke="#1E293B"/>
  <text x="24" y="36" fill="#38BDF8" font-family="Segoe UI, sans-serif" font-size="18" font-weight="700">{USERNAME} · GitHub Activity</text>
  <line x1="24" y1="52" x2="496" y2="52" stroke="#1E293B"/>
  <g fill="#CBD5E1" font-family="Segoe UI, sans-serif" font-size="12">
'''
for index, (label, value) in enumerate(rows):
    column = index // 3
    row = index % 3
    x = 24 + column * 240
    y = 82 + row * 34
    svg += f'    <text x="{x}" y="{y}" fill="#94A3B8">{text(label)}</text><text x="{x + 216}" y="{y}" text-anchor="end" font-weight="700" fill="#F8FAFC">{text(value)}</text>\n'

svg += '''  </g>
</svg>
'''

os.makedirs("profile", exist_ok=True)
with open("profile/stats-detailed.svg", "w", encoding="utf-8") as file:
    file.write(svg)

chart_x = 40
chart_width = 1120
chart_top = 54
chart_bottom = 174
chart_height = chart_bottom - chart_top
max_daily_contributions = max(
    (day["contributionCount"] for day in days),
    default=1,
)
day_step = chart_width / max(len(days), 1)
activity_bars = []
month_labels = []
for index, day in enumerate(days):
    x = chart_x + index * day_step
    count = day["contributionCount"]
    bar_height = count / max(max_daily_contributions, 1) * chart_height
    activity_bars.append(
        f'<rect x="{x:.2f}" y="{chart_bottom - bar_height:.2f}" '
        f'width="{max(day_step - 0.8, 1):.2f}" height="{bar_height:.2f}" '
        f'rx="1" fill="#7AA2F7" fill-opacity="{0.3 + 0.7 * count / max(max_daily_contributions, 1):.2f}">'
        f'<title>{text(day["date"])}: {count} contributions</title></rect>'
    )
    if day["date"].endswith("-01"):
        month = datetime.strptime(day["date"], "%Y-%m-%d").strftime("%b")
        month_labels.append(
            f'<text x="{x:.2f}" y="202" fill="#A9B1D6" font-size="11">{month}</text>'
        )

grid_lines = "".join(
    f'<line x1="{chart_x}" y1="{chart_top + chart_height * fraction:.2f}" '
    f'x2="{chart_x + chart_width}" y2="{chart_top + chart_height * fraction:.2f}" '
    f'stroke="#2A2B3C"/>'
    for fraction in (0, 0.5, 1)
)
activity_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="230" viewBox="0 0 1200 230" role="img" aria-label="GitHub contribution activity for {USERNAME} during the past 12 months">
  <rect width="1200" height="230" rx="10" fill="#1A1B27"/>
  <text x="40" y="32" fill="#C0CAF5" font-family="Segoe UI, sans-serif" font-size="17" font-weight="700">Contribution Activity</text>
  <text x="1160" y="32" text-anchor="end" fill="#A9B1D6" font-family="Segoe UI, sans-serif" font-size="12">Past 12 months</text>
  <g>{grid_lines}</g>
  <g>{''.join(activity_bars)}</g>
  <g font-family="Segoe UI, sans-serif">{''.join(month_labels)}</g>
</svg>
'''

with open("profile/contribution-activity.svg", "w", encoding="utf-8") as file:
    file.write(activity_svg)

language_colors = {
    "CSS": "#563D7C",
    "HTML": "#E34C26",
    "JavaScript": "#F1E05A",
    "Python": "#3572A5",
    "Shell": "#89E051",
    "TypeScript": "#3178C6",
}
palette = ["#6F42C1", "#D73A49", "#2B7489", "#B07219", "#701516", "#F34B7D"]
top_languages = sorted(language_totals.items(), key=lambda item: (-item[1], item[0]))[:8]
total_language_bytes = sum(language_totals.values())
bar_width = 252
bar_x = 24
bar_y = 54
bar_segments = []
language_rows = []
offset = 0
for index, (language, size) in enumerate(top_languages):
    color = language_colors.get(language, palette[index % len(palette)])
    percentage = size / total_language_bytes * 100 if total_language_bytes else 0
    segment_width = bar_width * size / total_language_bytes if total_language_bytes else 0
    if segment_width:
        bar_segments.append(
            f'<rect x="{bar_x + offset:.2f}" y="{bar_y}" width="{segment_width:.2f}" height="8" fill="{color}"/>'
        )
    offset += segment_width
    column = index // 4
    row = index % 4
    x = 24 + column * 132
    y = 87 + row * 20
    name = language if len(language) <= 14 else language[:13] + "..."
    language_rows.append(
        f'<circle cx="{x + 4}" cy="{y - 4}" r="4" fill="{color}"/>'
        f'<text x="{x + 13}" y="{y}" fill="#93C5FD" font-size="9.5">{text(name)}</text>'
        f'<text x="{x + 130}" y="{y}" text-anchor="end" fill="#CBD5E1" font-size="9.5">{percentage:.2f}%</text>'
    )

if not top_languages:
    language_rows.append(
        '<text x="24" y="91" fill="#CBD5E1" font-size="11">No public language data available</text>'
    )

languages_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="300" height="190" viewBox="0 0 300 190" role="img" aria-label="Most used languages for {USERNAME}">
  <rect width="300" height="190" rx="8" fill="#191B27"/>
  <text x="24" y="34" fill="#70A5FD" font-family="Segoe UI, sans-serif" font-size="17" font-weight="700">Most Used Languages</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_width}" height="8" rx="4" fill="#303849"/>
  {''.join(bar_segments)}
  <g font-family="Segoe UI, sans-serif">{''.join(language_rows)}</g>
</svg>
'''

stats_rows = [
    ("Total Stars Earned", star_count),
    ("Total Commits", collection["totalCommitContributions"]),
    ("Total PRs", collection["totalPullRequestContributions"]),
    ("Total Issues", collection["totalIssueContributions"]),
    ("Contributed to (last year)", collection["totalRepositoriesWithContributedCommits"]),
]
stats_text = []
for index, (label, value) in enumerate(stats_rows):
    y = 68 + index * 24
    stats_text.append(
        f'<circle cx="27" cy="{y - 4}" r="4" fill="#58A6FF"/>'
        f'<text x="40" y="{y}" fill="#CBD5E1" font-size="12" font-weight="600">{text(label)}</text>'
        f'<text x="264" y="{y}" text-anchor="end" fill="#CBD5E1" font-size="12" font-weight="700">{text(value)}</text>'
    )

ring_radius = 35
ring_circumference = 2 * 3.14159 * ring_radius
ring_progress = min(calendar["totalContributions"] / 500, 1) * ring_circumference
stats_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="470" height="190" viewBox="0 0 470 190" role="img" aria-label="GitHub statistics for {USERNAME}">
  <rect width="470" height="190" rx="8" fill="#0B1220"/>
  <text x="24" y="34" fill="#38BDF8" font-family="Segoe UI, sans-serif" font-size="17" font-weight="700">My GitHub Statistics</text>
  <g font-family="Segoe UI, sans-serif">{''.join(stats_text)}</g>
  <circle cx="394" cy="105" r="{ring_radius}" fill="none" stroke="#1E3A6B" stroke-width="6"/>
  <circle cx="394" cy="105" r="{ring_radius}" fill="none" stroke="#3B82F6" stroke-width="6" stroke-linecap="round" stroke-dasharray="{ring_progress:.2f} {ring_circumference:.2f}" transform="rotate(-90 394 105)"/>
  <text x="394" y="111" text-anchor="middle" fill="#CBD5E1" font-family="Segoe UI, sans-serif" font-size="17" font-weight="700">{text(grade)}</text>
</svg>
'''

with open("profile/top-langs.svg", "w", encoding="utf-8") as file:
    file.write(languages_svg)
with open("profile/stats.svg", "w", encoding="utf-8") as file:
    file.write(stats_svg)
