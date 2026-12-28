#!/bin/bash
cd /c/Users/Mahendra/tic-tac-toe
git add .gitignore main.py requirements.txt
git commit -m "$(cat <<'EOF'
Add a visual two-player Tic-Tac-Toe game.
EOF
)"
git status
