
import json
from pathlib import Path

api_folder = Path("API")

# Read GitHub profile
with open(api_folder / "github_profile.json") as file:
    profile = json.load(file)

# Read repository information
with open(api_folder / "repos.json") as file:
    repos = json.load(file)

# Generate Markdown report
report = []

report.append("# GitHub API Analysis\n")

report.append("## Profile Information\n")
report.append(f"- **Username:** {profile.get('login')}")
report.append(f"- **Name:** {profile.get('name')}")
report.append(f"- **Bio:** {profile.get('bio')}")
report.append(f"- **Public Repositories:** {profile.get('public_repos')}")
report.append(f"- **Followers:** {profile.get('followers')}")
report.append(f"- **Following:** {profile.get('following')}")
report.append(f"- **GitHub URL:** {profile.get('html_url')}\n")

report.append("## Repository Details\n")

for repo in repos:
    report.append(f"### {repo.get('name')}")
    report.append(f"- **Description:** {repo.get('description')}")
    report.append(f"- **Language:** {repo.get('language')}")
    report.append(f"- **Stars:** {repo.get('stargazers_count')}")
    report.append(f"- **Forks:** {repo.get('forks_count')}")
    report.append(f"- **Visibility:** {repo.get('visibility')}")
    report.append(f"- **URL:** {repo.get('html_url')}\n")

report.append("## API Summary\n")
report.append(f"- Total repositories retrieved: {len(repos)}")
report.append("- Data source: GitHub REST API")
report.append("- Data format: JSON")
report.append("- Processing language: Python")

with open(api_folder / "api_summary.md", "w") as file:
    file.write("\n".join(report))

print("GitHub API analysis completed!")
print("Report saved to API/api_summary.md")
