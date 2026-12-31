#!/usr/bin/env bash
# media.sh ICON : show a music button only while a player is open.
if playerctl status >/dev/null 2>&1; then echo "$1"; else echo; fi
