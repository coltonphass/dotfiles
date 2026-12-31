#!/usr/bin/env bash
# Do not disturb for COSMIC notifications; "toggle" switches it.
f="$HOME/.config/cosmic/com.system76.CosmicNotifications/v1/do_not_disturb"
state=$(cat "$f" 2>/dev/null || echo false)
if [ "${1:-}" = toggle ]; then
    mkdir -p "$(dirname "$f")"
    if [ "$state" = true ]; then printf false > "$f"; else printf true > "$f"; fi
    pkill -RTMIN+9 -x waybar
elif [ "$state" = true ]; then printf '{"text":"\\uf1f6  Quiet","class":"on","tooltip":"Do not disturb is on"}\n'
else printf '{"text":"\\uf0f3  Alerts","tooltip":"Click for do not disturb"}\n'; fi
