#!/bin/bash
set -e
V=$1
cd /home/claude/exe/yazi
python3 -c "import json;p='neutralino.config.json';c=json.load(open(p));c['version']='$V';json.dump(c,open(p,'w'),indent=2,ensure_ascii=False)"
cp /home/claude/exe/orig-win.exe bin/neutralino-win_x64.exe
rm -rf dist && npx neu build --embed-resources 2>&1 | grep -i "error\|generated"
node ../seticon.mjs dist/YaziCalismaKagidi/YaziCalismaKagidi-win_x64.exe /home/claude/exe/YaziCalismaKagidi.exe /home/claude/exe/icon.ico $V
ls -la /home/claude/exe/YaziCalismaKagidi.exe
