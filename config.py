import os
from collections.abc import Callable
import subprocess
import libqtile.resources
from libqtile import bar, layout, qtile, widget, hook
from libqtile.config import Click, Drag, Group, Key, Match, Output, Screen
from libqtile.lazy import lazy
from libqtile.utils import guess_terminal
import os
os.environ['XDG_DATA_DIRS'] = '/usr/share/qtile:/usr/local/share/:/usr/share/:/var/lib/flatpak/exports/share:/home/cloudpeea/.local/share/flatpak/exports/share'

# Autostart
@hook.subscribe.startup_once
def autostart():
    home = os.path.expanduser('~/.config/qtile/autostart.sh')
    subprocess.call(home)

# Variables
mod = "mod4"
terminal = "alacritty"
launcher = "rofi -show drun"
browser = "flatpak run app.zen_browser.zen"
chat = "flatpak run app.fluxer.Fluxer"
editor = "codium"

# Theme Selctor
    # Avalable Themes: [gruvbox, catppuccin]
THEME = "catppuccin"

# Theme Colors
themes = {
    "catppuccin": {
        "base": "#24273a",
         "accent": "#4a6b6b",
         "accent2": "#1a1a1a",
         "wallpaper": "/home/cloudpeea/Pictures/wallpapers/omarchy-linux-4-0-0-beta3-last-horizon-blink.jpg",
    },
    "gruvbox": {
        "base": "#111111",
        "accent": "#fbf1c7",
        "accent2": "#d5c4a1",
        "wallpaper": "/home/cloudpeea/Pictures/wallpapers/omarchy-linux-4-0-0-beta3-last-horizon-blink.jpg",
    }
}

# Universal Color Variables
color_base = themes[THEME]["base"] # Neutral Base
color_accent = themes[THEME]["accent"] # Border Focused
color_accent2 = themes[THEME]["accent2"] # Border Unfocused
wallpaper_image = themes[THEME]["wallpaper"] # Wallpaper

# Keybinds
keys = [
    # General Shortcuts
    #Key([mod, "shift"], "Return", lazy.spawn("vicinae toggle"), desc="Open Vicinae"),
    Key([mod, "shift"], "Return", lazy.spawn(launcher), desc="Open Rofi"),
    Key([mod], "Return", lazy.spawn(terminal), desc="Open Alacritty"),
    Key([mod], "Tab", lazy.window.kill(), desc="Kill/Close window"),
    Key([mod], "f11", lazy.window.toggle_fullscreen(), desc="Fullscreen Window",),
    Key([mod], "f", lazy.window.toggle_floating(), desc="Float window"),
    Key([mod, "shift"], "Tab", lazy.layout.toggle_split(), desc="Show split windows",),   
    Key([mod, "control"], "Escape", lazy.shutdown(), desc="Exit Qtile"),
    # Key([mod, "shift"], "q", lazy.layout.shuffle_down(), desc="Change layouts")

    # App Shortcuts
    # Key([mod], "j", lazy.spawn(browser), desc="Open Browser"),
    # Key([mod], "k", lazy.spawn(chat), desc="Open Chat Forum"),
    # Key([mod], ";", lazy.spawn(editor), desc="Open Code Editor"),

    # Config Related
    Key([mod], "Escape", lazy.reload_config(), desc="Reload config"),
    Key([mod, "control"], "Escape", lazy.shutdown(), desc="Exit Qtile"),

    # Change Window Focus
    Key([mod], "Left", lazy.layout.left(), desc="Move focus to left"),
    Key([mod], "Right", lazy.layout.right(), desc="Move focus to right"),
    Key([mod], "Down", lazy.layout.down(), desc="Move focus down"),
    Key([mod], "Up", lazy.layout.up(), desc="Move focus up"),
    Key([mod], "space", lazy.layout.next(), desc="Move window focus to other window"),
    
    # Move Windows
    Key([mod, "shift"], "Left", lazy.layout.shuffle_left(), desc="Move window to the left"),
    Key([mod, "shift"], "Right", lazy.layout.shuffle_right(), desc="Move window to the right"),
    Key([mod, "shift"], "Down", lazy.layout.shuffle_down(), desc="Move window down"),
    Key([mod, "shift"], "Up", lazy.layout.shuffle_up(), desc="Move window up"),
    
    # Resize Windows
    Key([mod, "mod1"], "Left", lazy.layout.shrink_main(), desc="Grow window to the left"),
    Key([mod, "mod1"], "Right", lazy.layout.grow_main(), desc="Grow window to the right"),
    Key([mod, "mod1"], "Down", lazy.layout.shrink(), desc="Grow window down"),
    Key([mod, "mod1"], "Up", lazy.layout.grow(), desc="Grow window up"),
    Key([mod], "n", lazy.layout.normalize(), desc="Reset all window sizes"), 
]

# Mouse
mouse = [
    Drag([mod], "Button1", lazy.window.set_position_floating(), start=lazy.window.get_position()),
    Drag([mod], "Button3", lazy.window.set_size_floating(), start=lazy.window.get_size()),
    Click([mod], "Button2", lazy.window.bring_to_front()),
]

# Tiling
layouts = [
    # Typical Dynamic(?) Tiling
    layout.MonadTall(
        margin = 10,
        border_normal = "#1a1a1a",
        border_focus = "#8b0000",
        border_width = 3,
    ),

    # Bsp-style tiling
    layout.Bsp(
        margin = 10,
        border_normal = "#1a1a1a",
        border_focus = "#8b0000",
        border_width = 3,
    ),

    # Worse Dwindle
    layout.Spiral(
        margin = 10,
        border_normal = "#1a1a1a",
        border_focus = "#8b0000",
        border_width = 3,
    ),

    # Fullscreen all apps
    layout.Max(
        margin = 10,
    ),
]

# Floating-Specific Settings
floating_layout = layout.Floating(
    float_rules=[
        # Run the utility of `xprop` to see the wm class and name of an X client.
        *layout.Floating.default_float_rules,
        Match(wm_class="confirmreset"),  # gitk
        Match(wm_class="makebranch"),  # gitk
        Match(wm_class="maketag"),  # gitk
        Match(wm_class="ssh-askpass"),  # ssh-askpass
        Match(title="branchdialog"),  # gitk
        Match(title="pinentry"),  # GPG key password entry
    ],
    border_normal = color_accent2,
    border_focus = color_accent,
    border_width = 3,
)

# UI Settings
screens = [
    Screen(
        # Bar
#        bottom=bar.Bar(
#            [
#                widget.CurrentLayout(), # Layout
#                widget.GroupBox(), # Desktops
#                widget.Prompt(),
#                widget.WindowName(), # Self-Explanatory
#                widget.Chord(
#                    chords_colors={
#                        "launch": ("#ff0000", "#ffffff"),
#                    },
#                    name_transform=lambda name: name.upper(),
#                ),
#                widget.Systray(), # System Tray
#                widget.Clock(format="%d/%m/%Y | %a %I:%M %p"), # Time & Date
#                widget.Sep(),
#                widget.Wlan(),
#                widget.Sep(),
#                widget.PulseVolume(),
#                widget.QuickExit(), # Shutdown Button
#            ],
#            24,
#            background = color_base,
#            # border_width=[2, 0, 2, 0],  # Draw top and bottom borders
#            # border_color=["ff00ff", "000000", "ff00ff", "000000"]  # Borders are magenta
#        ),
        wallpaper=wallpaper_image,
        wallpaper_mode="fill",
        # You can uncomment this variable if you see that on X11 floating resize/moving is laggy
        # By default we handle these events delayed to already improve performance, however your system might still be struggling
        # This variable is set to None (no cap) by default, but you can set it to 60 to indicate that you limit it to 60 events per second
        # x11_drag_polling_rate = 60,
    ),
]

'''
# Add key bindings to switch VTs in Wayland.
# We can't check qtile.core.name in default config as it is loaded before qtile is started
# We therefore defer the check until the key binding is run by using .when(func=...)
for vt in range(1, 8):
    keys.append(
        Key(
            ["control", "mod1"],
            f"f{vt}",
            lazy.core.change_vt(vt).when(func=lambda: qtile.core.name == "wayland"),
            desc=f"Switch to VT{vt}",
        )
    )
'''

groups = [Group(i) for i in "1234"]

for i in groups:
    keys.extend(
        [
            # mod + group number = switch to group
            Key(
                [mod],
                i.name,
                lazy.group[i.name].toscreen(),
                desc=f"Switch to group {i.name}",
            ),
            # mod + shift + group number = switch to & move focused window to group
            Key(
                [mod, "shift"],
                i.name,
                lazy.window.togroup(i.name, switch_group=True),
                desc=f"Switch to & move focused window to group {i.name}",
            ),
            # Or, use below if you prefer not to switch to that group.
            # # mod + shift + group number = move focused window to group
            # Key([mod, "shift"], i.name, lazy.window.togroup(i.name),
            #     desc="move focused window to group {}".format(i.name)),
        ]
    )

from libqtile.config import Group, Match

groups = [
    Group("1", label="", matches=[Match(wm_class="LibreWolf")]),          # Firefox
    Group("2", label="", matches=[Match(wm_class="Alacritty")]),        # Terminal (replace with your terminal's class)
    Group("3", label="", matches=[Match(wm_class="Thunar")]),           # File Manager (replace with your file manager's class)
    Group("4", label="", matches=[Match(wm_class="Games")]),            # Games (example for Steam)
]

widget_defaults = dict(
    font="sans",
    fontsize=12,
    padding=3,
)
extension_defaults = widget_defaults.copy()



# Instead of screens, you can define a function here to specify which Screen
# should correspond to which Output.
fake_screens: list[Screen] | None = None

# Instead of screens or fake screens, you can define a function here that
# returns a list of Screen objects based on the list of Outputs; that way you
# can decide based on e.g. the number of screens, or which ports are plugged
# in exactly what do render in each bar for each screen.
generate_screens: Callable[[list[Output]], list[Screen]] | None = None

# Drag floating layouts.

dgroups_key_binder = None
dgroups_app_rules = []  # type: list
follow_mouse_focus = True
bring_front_click = False
floats_kept_above = True
cursor_warp = False

auto_fullscreen = True
focus_on_window_activation = "smart"
focus_previous_on_window_remove = False
reconfigure_screens = True

# If things like steam games want to auto-minimize themselves when losing
# focus, should we respect this or not?
auto_minimize = True

# When using the Wayland backend, this can be used to configure input devices.
wl_input_rules = None

# xcursor theme (string or None) and size (integer) for Wayland backend
wl_xcursor_theme = None
wl_xcursor_size = 24

idle_timers = []  # type: list
idle_inhibitors = []  # type: list

# XXX: Gasp! We're lying here. In fact, nobody really uses or cares about this
# string besides java UI toolkits; you can see several discussions on the
# mailing lists, GitHub issues, and other WM documentation that suggest setting
# this string if your java app doesn't work correctly. We may as well just lie
# and say that we're a working one by default.
#
# We choose LG3D to maximize irony: it is a 3D non-reparenting WM written in
# java that happens to be on java's whitelist.
wmname = "LG3D"

#custom
import subprocess
import time
from libqtile import hook

@hook.subscribe.startup_complete
def start_color_tools():
    # Note: sleep(2) gives X11/Flatpak time to initialize display access
    # stderr redirect helps debug if vibrant-cli fails silently
    time.sleep(2)
    subprocess.Popen([
        "flatpak", "run", "--command=vibrant-cli",
        "io.github.libvibrant.vibrantLinux", "eDP", "2.90"
    ], stderr=open("/tmp/vibrant.log", "w"))

    # Note: xsct sets color temperature (3000K = warm). Runs natively, no sandbox issues
    subprocess.Popen(["xsct", "3000"])

