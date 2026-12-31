#!/usr/bin/env bash
# app.sh "Label" PATTERN : marks a bottom-bar app as running when a process matches.
if [ -n "${2:-}" ] && pgrep -u "$UID" -f -- "$2" >/dev/null; then
    printf '{"text":" ","class":"running","tooltip":"%s (running)"}\n' "$1"
else
    printf '{"text":" ","tooltip":"%s"}\n' "$1"
fi
