#!/usr/bin/env python3
"""Publish a GitHub release with one file (used by CircleCI jobs).

usage: release.py TAG TITLE NOTES FILE [FILE...]   (env: GITHUB_TOKEN, CIRCLE_SHA1, CIRCLE_PROJECT_USERNAME, CIRCLE_PROJECT_REPONAME)"""
import json, os, sys, urllib.request

tag, title, notes = sys.argv[1:4]
paths = sys.argv[4:]
repo = f"{os.environ['CIRCLE_PROJECT_USERNAME']}/{os.environ['CIRCLE_PROJECT_REPONAME']}"
head = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"}


def call(url, data=None, ctype="application/json", method=None):
    req = urllib.request.Request(url, data=data, headers={**head, "Content-Type": ctype}, method=method)
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read() or b"{}")


rel = call(f"https://api.github.com/repos/{repo}/releases", json.dumps({
    "tag_name": tag, "target_commitish": os.environ["CIRCLE_SHA1"], "name": title, "body": notes}).encode())
for path in paths:
    name = os.path.basename(path)
    with open(path, "rb") as f:
        call(f"https://uploads.github.com/repos/{repo}/releases/{rel['id']}/assets?name={name}", f.read(),
             "application/octet-stream")
print("RELEASE", rel["html_url"])
