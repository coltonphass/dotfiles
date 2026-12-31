#!/usr/bin/env bash
# Copy the live setup into this repo. Your home folder's path becomes @HOME@, which install.sh fills back in.
# Only what is listed here is ever copied. Review with "git diff" before you commit.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

FILES=(
    .bashrc
    .bashrc.d/catppuccin.sh
    .bashrc.d/tools.sh
    .config/starship.toml
    .config/xdg-terminals.list
    .config/environment.d/cosmic.conf
    .config/btop
    .config/cava/config
    .config/fastfetch
    .config/kitty
    .config/lazygit/config.yml
    .config/opencode/opencode.json
    .config/opencode/cli.json
    .config/rofi
    .config/steam-colors/colors.js
    .config/waybar
    .config/yazi
    .config/systemd/user/clip-history.service
    .config/systemd/user/local-ai.service
    .config/systemd/user/waybar-cosmic.service
    .config/cosmic/com.system76.CosmicComp/v1/autotile
    .config/cosmic/com.system76.CosmicSettings.Shortcuts
    .config/cosmic/com.system76.CosmicSettings.WindowRules
    .config/cosmic/com.system76.CosmicTheme.Dark
    .config/cosmic/com.system76.CosmicTheme.Dark.Builder
    .local/share/applications/used-apps.desktop
    .local/share/applications/youtube-music.desktop
    .local/share/icons/hicolor/scalable/apps/used-apps.svg
    .local/share/used-apps
)
for name in ai-code aimenu applauncher bar-open clip-history desk-viz keybinds local-ai nowplaying powermenu steam-colors \
            topbar used-apps volmenu wallpicker wallpicker-preview waybar-run; do
    FILES+=(".local/bin/$name")
done

rm -rf home extras
for path in "${FILES[@]}"; do
    if [ ! -e "$HOME/$path" ]; then echo "missing, skipped: $path"; continue; fi
    mkdir -p "home/$(dirname "$path")"
    cp -rL "$HOME/$path" "home/$path"
done

# Apps that keep their settings in a folder with a different name on each computer
mkdir -p extras/firefox extras/vesktop extras/vscode
for f in "$HOME"/.config/mozilla/firefox/*/chrome/user*.css "$HOME"/.mozilla/firefox/*/chrome/user*.css; do
    [ -e "$f" ] && cp "$f" extras/firefox/
done
cp "$HOME/.var/app/dev.vencord.Vesktop/config/vesktop/themes/system24-catppuccin-mocha.theme.css" extras/vesktop/
cp "$HOME/.config/Code/User/settings.json" extras/vscode/

find home extras -name __pycache__ -type d -prune -exec rm -rf {} +
grep -rlIF "$HOME" home extras | while IFS= read -r f; do sed -i "s#$HOME#@HOME@#g" "$f"; done
echo "Synced. Check it with: git status && git diff"
