#!/bin/bash
# Commit and push challenge/ to its branch. Refuses to push anything that holds a credential. Needs BRANCH, GH_PUSH_TOKEN.
cd "$1" || exit 1
git add -A >/dev/null 2>&1
git diff --cached --quiet 2>/dev/null || git commit -qm "Autosave $(date -u +%H:%M)" 2>/dev/null
git rev-parse -q --verify HEAD >/dev/null || exit 0
new=(HEAD); git rev-parse -q --verify refs/saved >/dev/null && new+=(^refs/saved)
if git log -p --format=%B "${new[@]}" | grep -qF -e "$CLAUDE_CODE_OAUTH_TOKEN" -e "$GH_PUSH_TOKEN"; then echo "NOT PUSHED: a commit holds a credential"; exit 1; fi
b64=$(printf 'x-access-token:%s' "$GH_PUSH_TOKEN" | base64 -w0); echo "::add-mask::$b64"
git -c "http.https://github.com/.extraheader=AUTHORIZATION: basic $b64" push -q "https://github.com/$GITHUB_REPOSITORY" "HEAD:refs/heads/$BRANCH" && git update-ref refs/saved HEAD && echo "saved $(git rev-parse --short HEAD) $(date -u +%H:%M)"
