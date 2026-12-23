#!/usr/bin/env bash
# Publish a folder (logs, screenshots) to a GitHub branch, so results can be read without opening CircleCI.
# usage: report.sh DIR BRANCH
set -u
dir=$1; branch=$2
[ -d "$dir" ] || exit 0
[ -n "${GITHUB_TOKEN:-}" ] || { echo "no GITHUB_TOKEN, nothing published"; exit 0; }
cd "$dir" && rm -rf .git && git init -q && git checkout -q -b "$branch"
echo "${CIRCLE_BRANCH:-} ${CIRCLE_SHA1:-} ${CIRCLE_BUILD_URL:-}" > _build.txt
git -c user.name=ci -c user.email=ci@local add -A
git -c user.name=ci -c user.email=ci@local commit -qm "CircleCI ${CIRCLE_JOB:-} ${CIRCLE_BUILD_NUM:-}"
git push -qf "https://x-access-token:${GITHUB_TOKEN}@github.com/${CIRCLE_PROJECT_USERNAME}/${CIRCLE_PROJECT_REPONAME}.git" "$branch" && echo "published to $branch"
