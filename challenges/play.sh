#!/bin/bash
# Play one challenge until the deadline. Needs RUN_ID, MINUTES, MODEL, HERE, CLAUDE_CODE_OAUTH_TOKEN; run in the toolkit's folder.
# Rory approved unattended play with permission checks off on these throwaway machines (24 December 2026).
set -u
end=$(( $(date +%s) + MINUTES*60 ))
brief=$(jq -r --arg i "$RUN_ID" '.[]|select(.id==$i)|"Run \(.id), \(.name). \(.brief)"' "$HERE/runs.json")
prompt="$(cat "$HERE/COMMON.md")
$brief"
more="Carry on with the run. Read challenge/NOTES.md if you have lost the thread. Commit as you go, and keep the notes current."
first=1
while left=$(( end - $(date +%s) )); [ "$left" -gt 120 ]; do
  t0=$(date +%s)
  if [ $first = 1 ]; then args=(-p "$prompt"); else args=(--continue -p "$more"); fi
  timeout "$left" claude "${args[@]}" --model "$MODEL" --dangerously-skip-permissions --output-format json > /tmp/out.json 2>/tmp/err.txt
  code=$?
  echo "== $(date -u +%H:%M) claude ended ($code) after $(( $(date +%s)-t0 )) s"
  jq -r '"turns \(.num_turns) error \(.is_error)\n\(.result // "")"' /tmp/out.json 2>/dev/null | head -c 1500; echo
  [ $code = 0 ] || head -c 600 /tmp/err.txt
  if jq -e '.is_error==false' /tmp/out.json >/dev/null 2>&1; then first=0
  elif [ $(( end - $(date +%s) )) -gt 900 ]; then echo "waiting ten minutes (a usage limit or an outage)"; sleep 600; fi
done
exit 0
