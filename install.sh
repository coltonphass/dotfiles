#!/usr/bin/env bash
# Install these dotfiles for the current user. Never uses sudo.
#   ./install.sh --dry-run   show what would change
#   ./install.sh             install; anything replaced is saved in ~/.local/state/dotfiles-backup
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
dry=no
case "${1:-}" in
    "") ;;
    --dry-run) dry=yes ;;
    *) sed -n '2,4s/^# //p' "$0"; exit 1 ;;
esac
backup="$HOME/.local/state/dotfiles-backup/$(date +%Y%m%d-%H%M%S)"
new=0 changed=0 same=0

put() {  # put SOURCE DESTINATION
    local src=$1 dest=$2 tmp
    tmp=$(mktemp)
    if grep -qI . "$src"; then sed "s#@HOME@#$HOME#g" "$src" > "$tmp"; else cp "$src" "$tmp"; fi
    if [ -f "$dest" ] && cmp -s "$tmp" "$dest"; then same=$((same + 1)); rm -f "$tmp"; return; fi
    if [ -e "$dest" ] || [ -L "$dest" ]; then changed=$((changed + 1)); echo "replace  $dest"; else new=$((new + 1)); echo "add      $dest"; fi
    if [ $dry = yes ]; then rm -f "$tmp"; return; fi
    if [ -e "$dest" ] || [ -L "$dest" ]; then
        mkdir -p "$backup/$(dirname "${dest#"$HOME"/}")"
        cp -P "$dest" "$backup/${dest#"$HOME"/}"
    fi
    mkdir -p "$(dirname "$dest")"
    if [ -x "$src" ]; then chmod 755 "$tmp"; else chmod 644 "$tmp"; fi
    mv -f "$tmp" "$dest"
}

while IFS= read -r -d '' f; do put "$f" "$HOME/${f#home/}"; done < <(find home -type f -print0 | sort -z)

# Firefox: the profile that is really used is the one with a prefs.js
for prefs in "$HOME"/.config/mozilla/firefox/*/prefs.js "$HOME"/.mozilla/firefox/*/prefs.js; do
    [ -e "$prefs" ] || continue
    profile=$(dirname "$prefs")
    for f in extras/firefox/*.css; do put "$f" "$profile/chrome/$(basename "$f")"; done
    line='user_pref("toolkit.legacyUserProfileCustomizations.stylesheets", true);'
    if ! grep -qsF "$line" "$profile/user.js"; then
        echo "turn on  custom styles in $profile/user.js"
        [ $dry = yes ] || echo "$line" >> "$profile/user.js"
    fi
done

vesktop="$HOME/.var/app/dev.vencord.Vesktop/config/vesktop"
if [ -d "$vesktop" ]; then
    for f in extras/vesktop/*.css; do put "$f" "$vesktop/themes/$(basename "$f")"; done
fi

echo
echo "$new new, $changed replaced, $same already up to date."
if [ $dry = yes ]; then echo "Dry run: nothing was changed."; exit 0; fi
[ -d "$backup" ] && echo "Your old files are in $backup"

# The shortcuts expect these here, wherever they were installed from
for tool in yazi cbonsai; do
    if [ ! -e "$HOME/.local/bin/$tool" ] && found=$(command -v "$tool"); then ln -s "$found" "$HOME/.local/bin/$tool"; fi
done

missing=()
for tool in waybar rofi kitty fastfetch starship eza bat zoxide fzf cava btop yazi lazygit cliphist wl-copy playerctl jq magick cbonsai; do
    if ! command -v "$tool" >/dev/null && [ ! -x "$HOME/.local/opt/waybar/bin/$tool" ]; then missing+=("$tool"); fi
done
if [ ${#missing[@]} -gt 0 ]; then echo "Still to install (see the README): ${missing[*]}"; fi

if [ "${DOTFILES_NO_SERVICES:-}" = 1 ]; then exit 0; fi
systemctl --user daemon-reload
if command -v cliphist >/dev/null; then systemctl --user enable --now clip-history.service; fi
if command -v waybar >/dev/null || [ -x "$HOME/.local/opt/waybar/bin/waybar" ]; then
    "$HOME/.local/bin/topbar" waybar
else
    echo "Waybar is not installed, so COSMIC's own bars stay. After installing it, run: topbar waybar"
fi
echo "Done. Log out and back in once, then press Super+F1 for the shortcuts."
