# dotfiles

Fedora and the COSMIC desktop in Catppuccin Mocha Mauve: square, matte and calm. No glow, no pulsing and very little motion, so it stays easy on the eyes.

![Four tiled windows: terminal, file manager, system monitor and music](screenshots/01-tiled.webp)

| | |
|---|---|
| **System** | Fedora 44, COSMIC (Wayland) |
| **Bars** | Waybar, top and bottom |
| **Menus** | rofi, plus three small GTK popups |
| **Terminal** | kitty, starship, fastfetch |
| **Files, git, system** | yazi, lazygit, btop |
| **Music** | Pear Desktop (YouTube Music), a custom player window, cava |
| **Discord** | Vesktop with system24 |
| **AI** | OpenCode, Claude Code and a local model, from one bar button |
| **Browser** | Firefox with custom styles |
| **Font** | JetBrainsMono Nerd Font |

## Screenshots

| | |
|---|---|
| ![VS Code, lazygit and a local AI chat](screenshots/11-coding.webp) Coding, with a private AI chat that runs on the PC | ![Discord, terminal and music](screenshots/12-discord.webp) Discord and music |
| ![Firefox, a bonsai and the file manager](screenshots/13-browsing.webp) Firefox, bonsai and Files | ![Plain desktop](screenshots/02-desktop.webp) The desktop |
| ![App launcher](screenshots/03-launcher.webp) App launcher | ![Wallpaper picker](screenshots/04-wallpapers.webp) Wallpaper picker with favourites |
| ![Used Apps folder](screenshots/05-used-apps.webp) Used Apps folder | ![AI menu open over OpenCode](screenshots/14-ai-menu.webp) AI menu, with OpenCode |
| ![Volume menu](screenshots/07-volume.webp) Volume menu | ![Power menu](screenshots/08-power.webp) Power menu |
| ![Clipboard history](screenshots/09-clipboard.webp) Clipboard history | ![Music bars](screenshots/10-music-bars.webp) Music bars on the desktop |

Every new terminal greets you with one of nine One Piece Jolly Rogers, never the same one twice in a row. They are drawn as text in [`draw.py`](home/.config/fastfetch/jolly-rogers/draw.py), so adding a crew is easy.

## Install

Made for Fedora with COSMIC on one ultrawide NVIDIA machine. Other setups may need small changes.

**1. Programs**

```sh
sudo dnf install waybar rofi kitty fastfetch eza bat zoxide fzf cava btop lazygit \
    cliphist wl-clipboard playerctl jq ImageMagick cbonsai gtk-layer-shell python3-gobject \
    pavucontrol papirus-icon-theme
```

These come from their own sites: [starship](https://starship.rs), [yazi](https://yazi-rs.github.io), [JetBrainsMono Nerd Font](https://www.nerdfonts.com) and, for the AI button, [Ollama](https://ollama.com).

**2. Dotfiles**

```sh
git clone https://github.com/coltonphass/dotfiles.git
cd dotfiles
./install.sh --dry-run   # see what would change
./install.sh
```

It never uses `sudo`. It does replace files such as `.bashrc` and your COSMIC shortcuts and colours, and saves the old ones in `~/.local/state/dotfiles-backup`. Log out and back in afterwards.

To go back to COSMIC's own bars, run `topbar cosmic`.

**3. Wallpapers**

They are not in this repo. The picker looks in `~/Pictures/Wallpapers/VectorZero`:

```sh
git clone --depth 1 --filter=blob:none --no-checkout https://github.com/VectorZeroAI/Wallpapers.git ~/Pictures/Wallpapers/VectorZero
cd ~/Pictures/Wallpapers/VectorZero
git sparse-checkout set --no-cone '/*' '!nsfw'   # everything except the adult folder
git checkout
```

It is a download of several gigabytes.

**4. Optional extras**

- **Weather:** the bar uses the location saved by the COSMIC weather applet. No location is stored here.
- **Music search and queue:** in Pear Desktop, turn on the API Server plugin. Put any name you like in `~/.config/nowplaying/pear-client-id`, open the music window and approve it once.
- **AI menu:** install [OpenCode](https://opencode.ai) and Claude Code so that `opencode` and `claude` are in `~/.local/bin`. In OpenCode, `/connect` adds a service and `/models` switches between them.
- **Local AI:** run `ollama pull qwen3.5:9b`. The AI menu starts it, and stops it to free the graphics card.
- **Discord:** pick the system24 theme in Vesktop's settings.
- **Steam:** run `steam-colors`, then restart Steam. `steam-colors remove` undoes it.
- **VS Code:** my settings are in [`extras/vscode`](extras/vscode/settings.json).

## Shortcuts

Super+F1 shows this list on screen.

![Every keyboard shortcut, grouped by what it does](screenshots/shortcuts-list.webp)

<details>
<summary>Shortcuts as text</summary>

#### Open & find

| Keys | What it does |
|---|---|
| Super | App launcher (rofi) |
| Super + Space | COSMIC search |
| Super + &#96; | Used Apps folder |
| Super + F1 | This shortcut list |
| Super + V | Clipboard history |
| Super + Ctrl + W | Random favourite wallpaper |
| Super + Shift + W | Wallpaper picker |
| Super + A | All apps |

#### Apps

| Keys | What it does |
|---|---|
| Super + Shift + F | File manager (yazi) |
| Super + T | Terminal (kitty) |
| Super + C | VS Code |
| Super + D | Discord (Vesktop) |
| Super + Shift + G | Steam |
| Super + Shift + A | Claude Code |
| Super + Shift + O | OpenCode |
| Super + Shift + I | AI menu |
| Super + Shift + T | System monitor (btop) |
| Super + B | Firefox |
| Super + F | Files |

#### Windows

| Keys | What it does |
|---|---|
| Super + Enter | Full screen |
| Super + Q | Close window |
| Super + M | Maximize (keeps the bars) |
| Super + G | Float or tile this window |
| Super + Y | Tiling on or off |
| Super + S | Stack windows as tabs |
| Super + O | Flip the split direction |
| Super + X | Swap two windows |
| Super + R | Grow window (then arrows) |
| Super + Shift + R | Shrink window (then arrows) |
| Super + Arrows | Move focus |
| Super + Shift + Arrows | Move window |
| Alt + Tab | Switch between open windows |

#### Workspaces

| Keys | What it does |
|---|---|
| Super + 1-9 | Go to workspace |
| Super + Shift + 1-9 | Send window to workspace |
| Super + Ctrl + Arrows | Next or previous workspace |
| Super + Ctrl + Shift + Arrows | Take window along |
| Super + W | Overview of everything |

#### Music

| Keys | What it does |
|---|---|
| Super + Shift + Y | YouTube Music app |
| Super + Shift + M | Music window |
| Super + Shift + Space | Play or pause music |
| Super + Shift + N | Next song |
| Super + Shift + P | Previous song |
| Super + Shift + V | Music bars on the desktop |

#### Inside the music window

| Keys | What it does |
|---|---|
| / | Search for a song |
| Space | Play or pause |
| N  P | Next, previous |
| ←  → | Seek 10 seconds |
| ↑  ↓ | Volume |
| U | Queue |
| L  S  R | Like, shuffle, repeat |
| O | Open YouTube Music (playlists) |
| Q | Close |

#### Extras

| Keys | What it does |
|---|---|
| Super + Shift + S | Screenshot |
| Super + Shift + D | Do not disturb |
| Super + Shift + B | Bonsai |

#### System

| Keys | What it does |
|---|---|
| Super + Shift + Esc | Power menu |
| Super + Shift + X | Volume menu |
| Super + Esc | Lock screen |
| Print Screen | Screenshot |
| Super + = | Zoom in |
| Super + - | Zoom out |

</details>

## Keeping it up to date

`./sync.sh` copies the live setup into this repo. It only takes the files it lists, and swaps the home folder's path for `@HOME@`.

## Credits

- **Wallpapers:** the [VectorZeroAI/Wallpapers](https://github.com/VectorZeroAI/Wallpapers) collection, built on [michaelScopic/Wallpapers](https://github.com/michaelScopic/Wallpapers). The art belongs to its original artists. If a piece in the screenshots is yours and you want a credit or a removal, please open an issue.
- **Colours:** [Catppuccin](https://github.com/catppuccin/catppuccin), including its btop and yazi themes
- **Discord theme:** [system24](https://github.com/refact0r/system24) by refact0r
- **Cursor in use:** [Bibata](https://github.com/ful1e5/Bibata_Cursor) by ful1e5, recoloured (not included)
- **Icons:** [Papirus](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme)
- **Weather data:** [MET Norway](https://api.met.no)
- **One Piece** is by Eiichiro Oda. The flags are fan art.

My own scripts and configs are under the [MIT license](LICENSE). Themes made by others keep their own licenses.
