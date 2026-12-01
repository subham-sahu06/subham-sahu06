"""Update the "Open Source Contributions" section in README.md.

Finds every pull request by USERNAME in repositories that USERNAME does not
own (so PRs into your own forks are skipped), keeps the ones that are open or
merged, and rewrites the section between the OSS-CONTRIBUTIONS markers.

The section starts with a row of totals. Below it every organization gets
its own collapsible card (click to open). Inside a card the PRs are grouped
by repository, strongest first.

Your own wording for a PR can be kept in scripts/oss_overrides.json.
"""

import html
import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GH_USERNAME", "subham-sahu06")
INCLUDE_OWNERS = {o.strip().lower() for o in os.environ.get("INCLUDE_OWNERS", "").split(",") if o.strip()}
ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
OVERRIDES = ROOT / "scripts" / "oss_overrides.json"
START = "<!-- OSS-CONTRIBUTIONS:START -->"
END = "<!-- OSS-CONTRIBUTIONS:END -->"

MERGED_BADGE = ('<img src="https://img.shields.io/badge/Merged-39D353?style=flat-square'
                '&logo=github&logoColor=0d1117" alt="Merged" />')
# Shown under the organization name for every PR from that organization,
# unless oss_overrides.json says otherwise.
ORG_SUBS = {
    "openprinting": "The Linux Foundation",
}

# Logo shown next to an organization's name. Keys are lower-case repo owners.
ORG_LOGOS = {
    "openprinting": "https://github.com/OpenPrinting.png?size=64",
}
ORG_EMOJI = "🧩"  # used when an organization has no logo

OPEN_BADGE = ('<img src="https://img.shields.io/badge/In%20Review-0d1117?style=flat-square'
              '&logo=github&logoColor=26A641" alt="In review" />')


def fetch_prs(token):
    query = f"author:{USERNAME} type:pr -user:{USERNAME}"
    items, page = [], 1
    while True:
        url = ("https://api.github.com/search/issues?"
               + urllib.parse.urlencode({"q": query, "per_page": 100, "page": page,
                                         "sort": "created", "order": "desc"}))
        req = urllib.request.Request(url, headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "User-Agent": "oss-contributions-updater",
        })
        with urllib.request.urlopen(req) as resp:
            data = json.load(resp)
        items.extend(data.get("items", []))
        if len(items) >= data.get("total_count", 0) or not data.get("items") or page >= 10:
            return items
        page += 1


def to_rows(items, overrides):
    rows = []
    for it in items:
        repo = it["repository_url"].split("/repos/", 1)[1]  # owner/name
        owner, name = repo.split("/")
        if INCLUDE_OWNERS and owner.lower() not in INCLUDE_OWNERS:
            continue  # only show the organizations listed in INCLUDE_OWNERS
        number = it["number"]
        merged = bool((it.get("pull_request") or {}).get("merged_at"))
        if it["state"] == "closed" and not merged:
            continue  # closed without merge: don't show
        key = f"{repo}#{number}"
        ov = overrides.get(key, {})
        # "owner", "repo" and "repo_url" in oss_overrides.json file a PR under
        # another repository, e.g. a PR to a contributor's fork of an
        # organization's repository.
        rows.append({
            "owner": ov.get("owner", owner),
            "repo": ov.get("repo", name),
            "repo_url": ov.get("repo_url", f"https://github.com/{repo}"),
            "merged": merged,
            "created": it["created_at"],
            "org": ov.get("org", owner),
            "sub": ov.get("sub", ORG_SUBS.get(owner.lower(), "")),
            "link_text": f"{name} #{number}",
            "url": it["html_url"],
            "desc": ov.get("desc", html.escape(it["title"])),
            "rank": ov.get("rank"),
        })
    # PRs with a "rank" in oss_overrides.json come first, in rank order
    # (1 = strongest), whether merged or not. The rest follow: merged
    # first, then newest first inside each group.
    rows.sort(key=lambda r: r["created"], reverse=True)
    rows.sort(key=lambda r: not r["merged"])
    rows.sort(key=lambda r: (r["rank"] is None, r["rank"] or 0))
    return rows


def badge(label, message, color, logo=None):
    """A large shields.io badge. label may be empty."""
    def esc(t):
        return urllib.parse.quote(t.replace("-", "--").replace("_", "__"))
    path = f"{esc(label)}-{esc(message)}-{color}" if label else f"{esc(message)}-{color}"
    url = f"https://img.shields.io/badge/{path}?style=for-the-badge&labelColor=0d1117"
    if logo:
        url += f"&logo={logo}&logoColor=39D353"
    alt = html.escape(f"{label} {message}".strip())
    return f'<img src="{url}" alt="{alt}" />'


def plural(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


def group(rows):
    """[(org, sub, owner, [(repo, repo_url, [row, ...]), ...]), ...] keeping the row order."""
    orgs = {}
    for r in rows:
        org = orgs.setdefault(r["org"], {"sub": r["sub"], "owner": r["owner"], "repos": {}})
        org["repos"].setdefault(r["repo"], {"url": r["repo_url"], "rows": []})["rows"].append(r)
    return [(name, o["sub"], o["owner"],
             [(repo, d["url"], d["rows"]) for repo, d in o["repos"].items()])
            for name, o in orgs.items()]


def render(rows):
    merged = sum(r["merged"] for r in rows)
    groups = group(rows)
    repos = sum(len(g[3]) for g in groups)
    out = [START, '<p align="center">',
           "  " + badge("Pull requests", str(len(rows)), "39D353", "github"),
           "  " + badge("Merged", str(merged), "39D353", "git"),
           "  " + badge("In review", str(len(rows) - merged), "26A641", "githubactions"),
           "  " + badge("Organizations", str(len(groups)), "39D353", "opensourceinitiative"),
           "  " + badge("Repositories", str(repos), "39D353"),
           "</p>", "",
           '<p align="center"><sub>Click an organization to see its pull requests</sub></p>', ""]
    for org, sub, owner, repo_list in groups:
        org_rows = [r for _, _, rs in repo_list for r in rs]
        org_merged = sum(r["merged"] for r in org_rows)
        logo = ORG_LOGOS.get(owner.lower())
        icon = (f'<img src="{logo}" width="36" height="36" align="center" alt="" />'
                if logo else ORG_EMOJI)
        head = f"{icon} {html.escape(org)}"
        if sub:
            head += f" <sub>· {html.escape(sub)}</sub>"
        stats = badge("", f"{plural(len(org_rows), 'PR')}", "39D353")
        if org_merged:
            stats += " " + badge("", f"{org_merged} merged", "238636")
        if len(org_rows) - org_merged:
            stats += " " + badge("", f"{len(org_rows) - org_merged} in review", "D29922")
        out += ["<details>", f"<summary><h3>{head}</h3> &nbsp; {stats}</summary>", "<br/>", "",
                "<table>",
                "<tr><th>Repository</th><th>Contribution</th><th>Status</th></tr>"]
        for repo, repo_url, repo_rows in repo_list:
            for i, r in enumerate(repo_rows):
                out.append("<tr>")
                if i == 0:
                    out.append(f'<td rowspan="{len(repo_rows)}" valign="top">'
                               f'<a href="{repo_url}"><b>{html.escape(repo)}</b></a>'
                               f"<br/><sub>{plural(len(repo_rows), 'PR')}</sub></td>")
                out += [
                    f'<td><a href="{r["url"]}">#{r["url"].rsplit("/", 1)[1]}</a>: {r["desc"]}</td>',
                    f"<td>{MERGED_BADGE if r['merged'] else OPEN_BADGE}</td>",
                    "</tr>",
                ]
        out += ["</table>", "</details>", ""]
    out.append(END)
    return "\n".join(out)


def main():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN is not set")
    overrides = json.loads(OVERRIDES.read_text()) if OVERRIDES.exists() else {}
    rows = to_rows(fetch_prs(token), overrides)
    text = README.read_text()
    if START not in text or END not in text:
        sys.exit("Markers not found in README.md")
    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    new_text = before + render(rows) + after
    if new_text != text:
        README.write_text(new_text)
        print(f"README updated with {len(rows)} contributions")
    else:
        print("No changes")


if __name__ == "__main__":
    main()
