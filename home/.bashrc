# .bashrc

# Source global definitions
if [ -f /etc/bashrc ]; then
    . /etc/bashrc
fi

# User specific environment
if ! [[ "$PATH" =~ "$HOME/.local/bin:$HOME/bin:" ]]; then
    PATH="$HOME/.local/bin:$HOME/bin:$PATH"
fi
export PATH

# Uncomment the following line if you don't like systemctl's auto-paging feature:
# export SYSTEMD_PAGER=

# User specific aliases and functions
if [ -d ~/.bashrc.d ]; then
    for rc in ~/.bashrc.d/*; do
        if [ -f "$rc" ]; then
            . "$rc"
        fi
    done
fi
unset rc
eval "$(starship init bash)"
# Greeting: picture and details if they fit, details only in a narrow window, nothing in a tiny one
if [[ $TERM_PROGRAM != vscode ]]; then
    _cols=$(tput cols 2>/dev/null || echo 80)
    if (( _cols >= 62 )); then
        # A random Jolly Roger, never the same one twice in a row
        _last=${XDG_RUNTIME_DIR:-/tmp}/jolly-roger-last
        _crew=$(printf '%s\n' ~/.config/fastfetch/jolly-rogers/*.txt | grep -vxF "$(command cat "$_last" 2>/dev/null)" | shuf -n 1)
        [[ -n $_crew ]] && printf '%s' "$_crew" > "$_last"
        fastfetch ${_crew:+--logo "$_crew"}
    elif (( _cols >= 36 )); then fastfetch --logo none
    fi
    unset _cols _last _crew
fi
alias ls='eza --icons --group-directories-first'
alias ll='eza -la --icons --group-directories-first'
alias cat='bat --theme="Catppuccin Mocha" --paging=never'
eval "$(zoxide init bash)"
