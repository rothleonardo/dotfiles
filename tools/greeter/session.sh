#!/bin/sh
# The greetd session of the Rice greeter, run as the `greeter` user.
# Installed to /usr/share/rice-greeter by tools/install-greeter.sh.
# When the greeter cannot run, a text login takes over the console.
# greetd gives a clean environment; the overrides are for testing.
share=${RICE_GREETER_SHARE:-/usr/share/rice-greeter}
data=${RICE_GREETER_DIR:-/var/cache/rice-greeter}
state=${RICE_GREETER_STATE:-/var/lib/rice-greeter/state.json}
export RICE_GREETER_SHARE="$share" RICE_GREETER=1
fallback() { exec agreety --cmd /bin/bash; }

HOME=$(mktemp -d "${XDG_RUNTIME_DIR:-/tmp}/rice-greeter.XXXXXX") || fallback
export HOME
unset XDG_CONFIG_HOME XDG_CACHE_HOME XDG_DATA_HOME XDG_STATE_HOME
: >"$HOME/.rice-greeter-home"
mkdir -p "$HOME/.config/rice" || fallback
cp -r "$share/rice/defaults" "$share/rice/themes" "$HOME/.config/rice/" || fallback

# Theme and keyboard of the last user must be there before anything starts.
user=$(jq -r '.user // ""' "$state" 2>/dev/null)
getent passwd "$user" >/dev/null 2>&1 ||
    user=$(getent passwd | awk -F: '$3 >= 1000 && $3 < 60000 && $7 !~ /(nologin|false)$/ { print $1; exit }')
RICE_GREETER_DIR=$data sh "$share/scripts/greeter-load.sh" "$user"

start-hyprland -- --config "$share/hyprland.lua" >"$HOME/hyprland.log" 2>&1
# $HOME is gone after the greeter: keep the last run's logs for debugging.
cp "$HOME/hyprland.log" "$HOME/qs.log" "${state%/*}/" 2>/dev/null
[ "$(cat "$HOME/qs-exit" 2>/dev/null)" = 0 ] || fallback
