#!/usr/bin/env python3
"""Coordination desk sync for the LPU Training Hub, run by .github/workflows/hub-pages.yml.

1. Makes sure the labels the request forms and the hub use exist (idempotent).
2. Writes a snapshot of every issue (open and closed) to the given JSON file, so the hub reads requests
   from its own site instead of the rate-limited GitHub API. The hub parses the form fields itself.

Usage: GITHUB_TOKEN=... GITHUB_REPOSITORY=owner/repo python3 scripts/hub_sync.py _site/data/requests.json
"""
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request

LABELS = {
    "type: session-report": ("0A5CFF", "Coordination desk: daily session report"),
    "type: schedule-change": ("B87D00", "Coordination desk: schedule change"),
    "type: trainer": ("6A35E8", "Coordination desk: trainer leave or substitution"),
    "type: lab-infra": ("0E8C8C", "Coordination desk: labs, accounts and infrastructure"),
    "type: escalation": ("D42A1E", "Coordination desk: escalation"),
    "type: placement": ("00804A", "Coordination desk: placement and drives"),
    "type: announcement": ("14161B", "Notice board"),
    "type: query": ("80858F", "Coordination desk: question"),
    "type: evaluation": ("5B5BD6", "Phase evaluation summary: bucket counts per batch"),
    "status: in progress": ("FBCA04", "Being worked on"),
    "status: blocked": ("B60205", "Waiting on a decision or another team"),
    "status: awaiting info": ("C5DEF5", "Waiting for the requester"),
    "priority: high": ("D93F0B", "Needs attention first"),
    "pinned": ("000000", "Announcement pinned to the top of the notice board"),
}
API = "https://api.github.com"


def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body else None, headers={
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "lpu-training-hub"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or "null")


def main(out):
    repo = os.environ["GITHUB_REPOSITORY"]
    have = set()
    for page in range(1, 10):
        got = call("GET", f"/repos/{repo}/labels?per_page=100&page={page}")
        have |= {x["name"] for x in got}
        if len(got) < 100:
            break
    for name, (color, desc) in LABELS.items():
        if name not in have:
            try:
                call("POST", f"/repos/{repo}/labels", {"name": name, "color": color, "description": desc})
                print("label created:", name)
            except urllib.error.HTTPError as e:  # a missing label only costs the hub its colour
                print("label not created:", name, e.code)

    issues = []
    for page in range(1, 50):
        got = call("GET", f"/repos/{repo}/issues?state=all&per_page=100&page={page}&sort=created&direction=desc")
        issues += [dict(number=x["number"], title=x["title"], body=x.get("body") or "", state=x["state"],
                        labels=[lb["name"] for lb in x["labels"]], created_at=x["created_at"], updated_at=x["updated_at"],
                        closed_at=x["closed_at"], comments=x["comments"], user=(x.get("user") or {}).get("login", ""),
                        html_url=x["html_url"]) for x in got if "pull_request" not in x]
        if len(got) < 100:
            break
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(dict(generated_at=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), issues=issues), f,
                  ensure_ascii=False, separators=(",", ":"))
    print(f"{len(issues)} issues written to {out}")


if __name__ == "__main__":
    main(sys.argv[1])
