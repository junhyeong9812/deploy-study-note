#!/bin/bash
# codex 리뷰 한 건을 세션과 분리해 돌린다: $1 = 리뷰 폴더(input.md 가 있다) → codex.md · codex.done
cd "$1" || exit 1
rm -f codex.done
cat input.md | codex exec --skip-git-repo-check --sandbox read-only -c model_reasoning_effort=medium --ephemeral -o codex.md - > codex.log 2>&1
echo "exit=$? $(date +%H:%M:%S) $(wc -c < codex.md 2>/dev/null)바이트" > codex.done
