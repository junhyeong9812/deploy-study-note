#!/bin/bash
# pr-merge.sh <저장소 폴더> <가지> <제목> <본문 파일> — 검사 → push → PR → 병합 커밋 → main 의 배포 워크플로가 끝나기를 기다려 결과를 찍는다.
set -u
D="$1"; B="$2"; T="$3"; BODY="$4"; S="$(dirname "$0")"
R="junhyeong9812/$(basename "$D")"
cd "$D" || exit 2
git fetch -q origin
N=$(git rev-list --count origin/main.."$B")
[ "$N" = 0 ] && { echo "[$B] 이미 main 에 있다"; exit 0; }
git merge-tree --write-tree origin/main "$B" >/dev/null 2>&1 || { echo "[$B] origin/main 과 충돌 — 멈춤"; exit 3; }
python3 "$S/push-scan.py" . origin/main "$B" > /tmp/claude-1000/scan.$$ ; tail -1 /tmp/claude-1000/scan.$$; if ! grep -q "확인 필요 0" /tmp/claude-1000/scan.$$ && [ "${SCAN_OK:-}" != "$B" ]; then grep "확인 필요" /tmp/claude-1000/scan.$$ | cut -c1-200; echo "[$B] 검사에 걸린 것이 있다 — 확인한 뒤 SCAN_OK=$B 로 다시"; exit 8; fi
git push -q origin "$B" 2>/dev/null || { echo "[$B] push 실패"; exit 4; }
URL=$(gh pr create --repo "$R" --base main --head "$B" --title "$T" --body-file "$BODY" 2>/dev/null) || { echo "[$B] PR 만들기 실패"; exit 5; }
gh pr merge "$URL" --merge >/dev/null 2>&1 || { echo "[$B] 병합 실패 $URL"; exit 6; }
SHA=$(gh pr view "$URL" --json mergeCommit --jq .mergeCommit.oid)
echo "[$B] 병합 $URL (커밋 $N · ${SHA:0:7})"
# 배포 워크플로를 기다린다(없으면 건너뜀)
for i in $(seq 1 12); do RID=$(gh run list --repo "$R" --commit "$SHA" --json databaseId --jq '.[0].databaseId' 2>/dev/null); [ -n "$RID" ] && break; sleep 5; done
[ -z "${RID:-}" ] && { echo "[$B] 워크플로 실행 없음"; exit 0; }
gh run watch "$RID" --repo "$R" --exit-status >/dev/null 2>&1; RC=$?
gh run view "$RID" --repo "$R" --json conclusion,name,url --jq '"['"$B"'] 워크플로 \(.name): \(.conclusion) \(.url)"'
CONC=$(gh run view "$RID" --repo "$R" --json conclusion --jq .conclusion 2>/dev/null)
[ "$CONC" = success ] && RC=0   # watch 가 중간에 끊겨도 마지막 결론을 다시 물어 판정한다
[ $RC = 0 ] || { echo "[$B] 실패한 단계:"; gh run view "$RID" --repo "$R" --json jobs --jq '.jobs[] | select(.conclusion!="success") | "  \(.name): \(.conclusion) — " + ([.steps[] | select(.conclusion=="failure") | .name] | join(", "))'; exit 7; }
