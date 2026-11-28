#!/usr/bin/env bash
# 사용: hidden-fix-test.sh <작업 폴더> <이름>  — 전체 테스트를 한 번 돌리고 결과를 센다
S=/tmp/claude-1000/-home-jun-project-deploy-study-note/e79bd2ff-e7e5-490b-8eec-d6558416aba2/scratchpad
cd "$1" || exit 1; name=$2; extra=${3:-}
docker run --rm -v "$PWD":/app alpine sh -c 'rm -rf /app/build/test-results/test' >/dev/null 2>&1
docker run --rm --name backend-requestid-$name -v "$PWD":/app -v backend-history-gradle-home:/root/.gradle -w /app eclipse-temurin:21-jdk bash -c "apt-get update -qq >/dev/null 2>&1 && apt-get install -y -qq git >/dev/null 2>&1 && git --version && ./gradlew test --rerun --console=plain $extra" > $S/requestid-$name.log 2>&1; echo "exit=$?"
grep -E "^e: " $S/requestid-$name.log | head -5
python3 $S/h1-count.py build/test-results/test | cut -c1-220
docker run --rm -v "$PWD":/app alpine chown -R 1000:1000 /app/build /app/.gradle /app/.kotlin >/dev/null 2>&1
