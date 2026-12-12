#!/usr/bin/env bash
# Installs the fonts the engine expects (both SIL Open Font License, from the Google Fonts repo).
# Anton = condensed title font. Inter = bubble/caption font (skipped if already installed).
set -e
mkdir -p "$HOME/.fonts"
base=https://raw.githubusercontent.com/google/fonts/main/ofl
fc-list | grep -qi "Anton" || curl -sSLf -o "$HOME/.fonts/Anton-Regular.ttf" "$base/anton/Anton-Regular.ttf"
fc-list | grep -qi "Inter" || curl -sSLf -o "$HOME/.fonts/Inter.ttf" "$base/inter/Inter%5Bopsz,wght%5D.ttf"
fc-cache -f >/dev/null
fc-list | grep -iE "Anton|Inter" | head -3
