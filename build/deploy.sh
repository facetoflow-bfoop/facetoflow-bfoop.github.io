#!/bin/bash
# 사이트 저장소에 올리기: 사이트 파일 + build/(빌드 소스) 동기화, .github 유지
set -e
MSG="$1"; R=/home/user/jomun-app
cd ~/work && cp index.html /mnt/user-data/outputs/pub/index.html && python3 mksite.py >/dev/null
cd $R && git pull -q site main
find . -mindepth 1 -maxdepth 1 ! -name .git ! -name .github ! -name build ! -name README.md -exec rm -rf {} +
cp -r ~/work/site/. .
find build -mindepth 1 -maxdepth 1 ! -name .gitignore ! -name changes -exec rm -rf {} +
(cd ~/work && tar cf - --exclude=./d --exclude=./site --exclude=__pycache__ --exclude=./index.html --exclude=./page.html --exclude='*_before*' --exclude='./*.png' --exclude='*검수*' --exclude='./t[0-9]*.py' --exclude=./t.py .) | tar xf - -C build
git add -A
git -c user.name="facetoflow-bfoop" -c user.email="facetoflow-bfoop@users.noreply.github.com" commit -qm "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01V5QWfscTRd5Z1GHkfTwvhj"
git -c push.negotiate=true push -q site main && echo pushed
