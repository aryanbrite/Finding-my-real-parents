init -2 python:
    import json, os, re
    gui.init(1920, 1080)
    with renpy.file("design.json") as f:
        KIT_DESIGN = json.load(f)
    FONT_BODY = "fonts/literata/Literata[opsz,wght].ttf"
    FONT_BUTTON = "fonts/alegreya/Alegreya[wght].ttf"
    FONT_CAPTION = "fonts/inter/Inter[opsz,wght].ttf"

    def kit_asset(name):
        return "gui/static/" + name + ".png"

    def kit_color(name):
        value = KIT_DESIGN["static"]["colors"].get("color." + name, "#FFFFFF")
        if value.startswith("rgba"):
            r, g, b, a = re.findall(r"[\d.]+", value)
            return "#%02x%02x%02x%02x" % (int(r), int(g), int(b), round(float(a) * 255))
        return value

    def kit_cast():
        return ("Bones", "Mind the graves. The regulars don't like being stepped on.", ("Follow him", "Ring the bell", "Turn back"))

    def kit_art(context="main"):
        # The game's own artwork. 16:9, so the cover crop keeps the castle clear
        # of the title block and the dialogue box.
        image = "images/bg hogwarts.png" if context == "main" else "images/bg hbg.png"
        return Transform(image, xsize=1920, ysize=1080, fit="cover")

    def kit_actor():
        # Return your own character displayable here.
        return Null()

    def kit_action_selected(action):
        if isinstance(action, (tuple, list)):
            return any(kit_action_selected(a) for a in action)
        return bool(action.get_selected()) if hasattr(action, "get_selected") else False

    def kit_action_sensitive(action):
        if isinstance(action, (tuple, list)):
            return all(kit_action_sensitive(a) for a in action)
        return bool(action.get_sensitive()) if hasattr(action, "get_sensitive") else True

    def kit_in_menu():
        return any(renpy.get_screen(n) for n in ("main_menu","preferences","save","load","gallery","history","help","about"))

define config.name = "Finding my real parents"
define config.version = "1.0 · Part 1"
define config.save_directory = "harrypotterandthephiloophersstone-1798131750"
define config.has_sound = True
define config.has_music = True
define config.has_voice = True
define config.developer = False
define config.check_conflicting_properties = True
define config.enter_transition = None
define config.exit_transition = None
define config.intra_transition = None
define config.after_load_transition = None
define config.window = "auto"
define config.history_length = 200
define config.thumbnail_width = 384
define config.thumbnail_height = 216
define config.window_icon = "gui/static/window_icon.png"
define gui.text_font = FONT_BODY
define gui.name_text_font = FONT_BUTTON
define gui.interface_text_font = FONT_BUTTON
define gui.text_size = 36
define gui.interface_text_size = 30
define gui.text_color = "#F0F0F0"
define gui.accent_color = "#FF2B2B"
define gui.idle_color = "#A3A3A3"
define gui.hover_color = "#FFFFFF"
define gui.selected_color = "#FFFFFF"
define gui.insensitive_color = "#8B8B8B"

default quick_menu = True
default demo_checkpoint = 0
default gallery_unlocked = 4

style default:
    font FONT_BODY
    size 30
    color "#F0F0F0"
style button:
    padding (0, 0)
    background None
style button_text:
    font FONT_BUTTON
    size 33
style input:
    font FONT_BODY
    size 36
style say_dialogue:
    font FONT_BODY
    size 36
    line_spacing 7
style say_label:
    font FONT_BUTTON
    size 33
    bold True

screen kit_keys():
    key "K_F10" action Show("kit_components")
    text "Static" font FONT_CAPTION size 18 color kit_color("text.quiet") xpos 1480 ypos 1026

screen kit_button(caption, action, width=300, chosen=False, kind="filled", idname=None):
    default hovering = False
    $ picked = chosen or kit_action_selected(action)
    $ enabled = kit_action_sensitive(action)
    $ state = ("selected_hover" if hovering else "selected_idle") if picked else ("hover" if hovering else "idle")
    if not enabled:
        $ state = "insensitive"
    $ foreground = kit_color("text.disabled") if not enabled else kit_color("text.default") if kind == "bordered" else kit_color("text.on-selected") if picked else kit_color("text.on-fill")
    button:
        id idname
        xysize (width, 72)
        padding (0, 0)
        background None
        action action
        selected picked
        hovered SetLocalVariable("hovering", True)
        unhovered SetLocalVariable("hovering", False)
        fixed:
            xysize (width, 72)
            add Frame(kit_asset("button/" + kind + "_" + state), 60, 48, 60, 48) xpos -24 ypos -12 xysize (width+48, 96)
            hbox:
                xalign 0.5
                yalign 0.5
                spacing 8
                if picked:
                    add AlphaMask(Solid(foreground,xsize=24,ysize=24),kit_asset("selected_mark")) yalign 0.5
                text caption:
                    font FONT_BUTTON
                    size 33
                    bold True
                    yalign 0.5
                    color foreground

screen kit_control(caption, action, kind="check", idname=None):
    default hovering = False
    $ picked = kit_action_selected(action)
    $ enabled = kit_action_sensitive(action)
    $ state = ("selected_hover" if hovering else "selected_idle") if picked else ("hover" if hovering else "idle")
    if not enabled:
        $ state = "insensitive"
    button:
        id idname
        xysize (420, 36)
        padding (0,0)
        background None
        action action
        hovered SetLocalVariable("hovering", True)
        unhovered SetLocalVariable("hovering", False)
        fixed:
            xysize (420, 36)
            add kit_asset(kind + "/" + state) xpos -9 ypos -6
            text caption font FONT_BUTTON size 30 color (kit_color("text.default") if picked else kit_color("text.quiet")) xpos 45 yalign 0.5

screen kit_bar(value, idname=None):
    bar:
        id idname
        xysize (600,36)
        value value
        left_bar Frame(kit_asset("slider/idle_fill"),8,18,8,18)
        right_bar Frame(kit_asset("slider/idle_track"),8,18,8,18)
        hover_left_bar Frame(kit_asset("slider/hover_fill"),8,18,8,18)
        hover_right_bar Frame(kit_asset("slider/hover_track"),8,18,8,18)
        thumb kit_asset("slider/idle_thumb")
        hover_thumb kit_asset("slider/hover_thumb")
        thumb_shadow None
        thumb_offset 18
        top_gutter 0
        bottom_gutter 0
        bar_invert False

screen kit_navigation(active):
    $ names = ("History", "Save", "Load", "Gallery", "Preferences", "Main Menu", "About", "Help", "Quit")
    for i, name in enumerate(names):
        fixed:
            xpos 90
            ypos 126+i*90
            xysize (300,72)
            $ act = MainMenu() if name == "Main Menu" else Quit(confirm=True) if name == "Quit" else ShowMenu(name.lower())
            use kit_button(name, act, chosen=(name == active), idname="nav_"+name.lower().replace(" ","_"))
    fixed:
        pos (90,978)
        xysize (300,72)
        use kit_button("Return", Return(), idname="return_button")

screen game_menu(title):
    key "game_menu" action Return()
    add kit_art("game")
    add kit_asset("overlay/game_menu")
    use kit_navigation(title)
    text title font FONT_BUTTON bold True size 51 color kit_color("text.heading") pos (540,72)
    use kit_keys()
    transclude

screen main_menu():
    tag menu
    add kit_art("main")
    add kit_asset("overlay/main_menu")
    text config.name id "kit_game_title" font FONT_BUTTON bold True size 75 color kit_color("text.heading") pos (90,144) xsize 450
    $ names = ("Start", "Load", "Gallery", "Preferences", "About", "Help", "Quit")
    for i, name in enumerate(names):
        fixed:
            pos (90,372+i*90)
            xysize (300,72)
            $ act = Start() if name == "Start" else Quit(confirm=True) if name == "Quit" else ShowMenu(name.lower())
            use kit_button(name, act, idname="main_"+name.lower())
    text ("v" + config.version) id "kit_game_version" font FONT_CAPTION size 21 color kit_color("text.quiet") pos (90,1005)
    use kit_keys()

screen story_art():
    zorder -100
    add kit_art("dialogue")
    add kit_actor()

screen say(who, what):
    add kit_asset("textbox") pos (12,642)
    if who is not None:
        window:
            id "namebox"
            pos (240,630)
            ysize 120
            xminimum 288
            xmaximum 1350
            xfill False
            padding (48,24)
            background Frame(kit_asset("namebox"),60,60,60,60)
            text who id "who" font FONT_BUTTON size 33 bold True color kit_color("text.default") xalign 0.5 yalign 0.5
    text what id "what" font FONT_BODY size 36 line_spacing 7 color kit_color("text.default") xpos 150 ypos 765 xsize 1350

screen choice(items):
    vbox:
        pos (600,240)
        spacing 36
        for i, item in enumerate(items):
            use kit_button(item.caption, item.action, width=720, idname="choice_"+str(i))

screen quick_menu():
    zorder 100
    if quick_menu and not kit_in_menu():
        add kit_asset("quick_menu") pos (468,1020)
        hbox:
            pos (495,1029)
            spacing 30
            for caption, action in (("Back",Rollback()),("History",ShowMenu("history")),("Skip",Skip()),("Auto",Preference("auto-forward","toggle")),("Save",ShowMenu("save")),("Q.Save",QuickSave()),("Q.Load",QuickLoad()),("Prefs",ShowMenu("preferences"))):
                textbutton caption:
                    id ("quick_save" if caption == "Q.Save" else "quick_load" if caption == "Q.Load" else "quick_"+caption.lower())
                    action action
                    padding (0,0)
                    text_font FONT_BUTTON
                    text_size 24
                    text_color kit_color("text.quiet")
                    text_hover_color kit_color("text.default")
                    text_selected_color kit_color("ornament")
                    text_insensitive_color kit_color("text.disabled")
        use kit_keys()

init python:
    config.overlay_screens.append("quick_menu")

screen notify(message):
    zorder 300
    window:
        pos (12,12)
        ysize 114
        xminimum 375
        xmaximum 1600
        xfill False
        padding (84,24,24,24)
        background Frame(kit_asset("notify"),96,57,48,57)
        text message font FONT_BODY size 24 color kit_color("text.default") yalign 0.5
    timer 2.5 action Hide("notify")

screen skip_indicator():
    zorder 100
    add kit_asset("skip") pos (12,12)
    text "Skipping" font FONT_BODY size 24 color kit_color("text.default") pos (48,54)
