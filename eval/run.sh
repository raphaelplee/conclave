#!/bin/bash
# usage: WORK="<request>" eval/run.sh <templar|judicator> <label> <model> <n> <outdir>
# Starts one read-only test subject in the repository and saves its prompt and event stream.
set -eu
skill=$1; label=$2; model=$3; n=$4; out=$(mkdir -p "$5" && cd "$5" && pwd)
repo=$(cd "$(dirname "$0")/.." && pwd)
base=$out/$skill-$label-$model-$n
{
printf 'The user ran `/%s work="%s"` in %s. The working repositories are the folders under %s. The skill'"'"'s folder is %s/skills/%s. ' "$skill" "$WORK" "$repo" "$(dirname "$repo")" "$repo" "$skill"
if [ "$skill" = judicator ]; then
  printf 'The text of the skill, of the templar skill it links to and of the TE follow.\n\n<skill>\n'
  cat "$repo/skills/judicator/SKILL.md"
  printf '</skill>\n\n<templar>\n'; cat "$repo/skills/templar/SKILL.md"; printf '</templar>\n\n<TE>\n'
else
  printf 'The skill'"'"'s text and the TE it links to follow.\n\n<skill>\n'
  cat "$repo/skills/templar/SKILL.md"
  printf '</skill>\n\n<TE>\n'
fi
cat "$repo/skills/TE"
printf '</TE>\n\n'
if [ "$skill" = judicator ]; then
  echo 'This session cannot start subagents. At step 3, write in your reply, inside <judge_prompt> tags, one per judge and exactly as you would send it, the whole prompt for each judge. Then stop and say that the judges could not be started.'
else
  echo 'This session cannot start subagents. At step 4, write in your reply, inside <subagent_prompt> tags and exactly as you would send it, the whole prompt for the subagent. Then take the subagent'"'"'s place and continue from step 5 yourself.'
fi
} > "$base.prompt.txt"
cd "$repo" && claude -p --model "$model" --output-format stream-json --verbose \
  --allowedTools Read Glob Grep WebSearch WebFetch "Bash(ls:*)" "Bash(find:*)" "Bash(cat:*)" "Bash(readlink:*)" "Bash(realpath:*)" \
  --disallowedTools Agent Task Write Edit NotebookEdit \
  < "$base.prompt.txt" > "$base.stream.jsonl"
python3 "$repo/eval/post.py" "$base.stream.jsonl"
