screen preferences():
    tag menu
    use game_menu("Preferences"):
        for label, y in (("Display",195),("Skip",435),("Rollback Side",705)):
            text label font FONT_BUTTON bold True size 36 color kit_color("text.heading") pos (540,y)
        fixed:
            pos (540,270)
            use kit_control("Window", Preference("display","window"), "radio", "window_control")
        fixed:
            pos (540,330)
            use kit_control("Fullscreen", Preference("display","fullscreen"), "radio", "fullscreen_control")
        fixed:
            pos (540,510)
            use kit_control("Unseen Text", Preference("skip","toggle"), idname="unseen_control")
        fixed:
            pos (540,570)
            use kit_control("After Choices", Preference("after choices","toggle"))
        fixed:
            pos (540,630)
            use kit_control("Transitions", Preference("transitions","toggle"))
        for caption, value, y in (("Disable","disable",780),("Left","left",840),("Right","right",900)):
            fixed:
                pos (540,y)
                use kit_control(caption,Preference("rollback side",value),"radio")
        for i, (caption, pref) in enumerate((("Text Speed","text speed"),("Auto-Forward Time","auto-forward time"),("Music Volume","music volume"),("Sound Volume","sound volume"),("Voice Volume","voice volume"))):
            text caption font FONT_BUTTON size 24 color kit_color("text.default") pos (1080,210+i*120)
            fixed:
                pos (1080,252+i*120)
                use kit_bar(Preference(pref), idname="pref_bar_"+str(i))
        fixed:
            pos (1080,810)
            use kit_control("Mute All", Preference("all mute","toggle"), idname="mute_control")

screen save():
    tag menu
    use file_slots("Save")

screen load():
    tag menu
    use file_slots("Load")

screen kit_slot(slot, mode):
    default hovering = False
    $ time = FileTime(slot,format="%b %d %Y, %H:%M",empty="Empty slot")
    button:
        id "slot_"+str(slot)
        xysize (414,324)
        action (FileSave(slot) if mode == "Save" else FileLoad(slot))
        hovered SetLocalVariable("hovering",True)
        unhovered SetLocalVariable("hovering",False)
        key "save_delete" action FileDelete(slot)
        fixed:
            xysize (414,324)
            add kit_asset("slot/hover" if hovering else "slot/idle") pos (-24,-24)
            add AlphaMask(Transform(FileScreenshot(slot,empty=Null(width=384,height=216)),xsize=384,ysize=216),"gui/thumbnail-mask.svg") pos (15,15)
            text time font FONT_CAPTION size 21 color kit_color("text.quiet") pos (15,240)
            if FileLoadable(slot):
                text FileSaveName(slot) font FONT_BODY size 24 color kit_color("text.default") pos (15,279) xmaximum 384

screen file_slots(title):
    use game_menu(title):
        for i in range(6):
            fixed:
                pos (546+(i%3)*444,198+(i//3)*369)
                xysize (414,324)
                use kit_slot(i+1,title)
        hbox:
            pos (900,936)
            spacing 30
            textbutton "<" action FilePagePrevious() text_font FONT_BUTTON text_size 24 text_color kit_color("text.quiet") text_hover_color kit_color("text.default")
            for caption, page in (("A","auto"),("Q","quick"),("1","1"),("2","2"),("3","3"),("4","4"),("5","5"),("6","6")):
                textbutton caption:
                    action FilePage(page)
                    tooltip ("Automatic saves" if page == "auto" else "Quick saves" if page == "quick" else "Page "+page)
                    text_font FONT_BUTTON
                    text_size 24
                    text_color kit_color("text.quiet")
                    text_selected_color kit_color("text.default")
                    text_selected_underline True
                    text_hover_color kit_color("text.default")
            textbutton ">" action FilePageNext() text_font FONT_BUTTON text_size 24 text_color kit_color("text.quiet") text_hover_color kit_color("text.default")
        $ tooltip = GetTooltip()
        if tooltip:
            text tooltip font FONT_CAPTION size 21 color kit_color("text.quiet") pos (900,1002)

screen gallery():
    tag menu
    use game_menu("Gallery"):
        for i in range(6):
            fixed:
                pos (546+(i%3)*432,198+(i//3)*264)
                xysize (402,234)
                use kit_gallery_thumb(i)

screen kit_gallery_thumb(index):
    default hovering = False
    $ locked = index >= gallery_unlocked
    $ gallery_art = ("images/bg hogwarts.png", "images/bg hbg.png", "images/bg firstnight.png", "images/bg harrysitting.png")
    $ placeholder = Transform(gallery_art[index % len(gallery_art)], xsize=1920, ysize=1080, fit="cover")
    button:
        id "gallery_"+str(index)
        xysize (402,234)
        action (NullAction() if locked else Show("gallery_image",image=placeholder))
        sensitive not locked
        hovered SetLocalVariable("hovering",True)
        unhovered SetLocalVariable("hovering",False)
        fixed:
            xysize (402,234)
            add kit_asset("gallery/locked" if locked else "gallery/hover" if hovering else "gallery/idle") pos (-24,-24)
            if locked:
                text "Locked" font FONT_BUTTON size 24 color kit_color("text.inactive") xpos 201 ypos 132 xanchor 0.5
            else:
                add AlphaMask(Transform(placeholder,xsize=384,ysize=216,fit="cover"),"gui/thumbnail-mask.svg") pos (9,9)

screen gallery_image(image):
    modal True
    zorder 250
    add Solid("#101014F5")
    add Transform(image,xsize=1700,ysize=920,fit="contain") xalign 0.5 yalign 0.5
    key "dismiss" action Hide("gallery_image")
    textbutton "Close" pos (1700,1000) action Hide("gallery_image") text_font FONT_BUTTON text_size 30 text_color "#FFFFFF"

screen history():
    tag menu
    predict False
    use game_menu("History"):
        viewport:
            id "history_viewport"
            pos (540,174)
            xysize (1340,780)
            mousewheel True
            draggable True
            arrowkeys True
            pagekeys True
            yinitial 1.0
            vbox:
                spacing 36
                for entry in _history_list:
                    hbox:
                        spacing 30
                        text (entry.who or "") font FONT_BUTTON size 30 bold True color kit_color("text.default") xsize 225
                        text entry.what font FONT_BODY size 30 line_spacing 6 color kit_color("text.default") xsize 1080
        vbar:
            value YScrollValue("history_viewport")
            pos (1890,174)
            xysize (15,780)
            base_bar Frame(kit_asset("scrollbar/idle_track"),0,7,0,7)
            hover_base_bar Frame(kit_asset("scrollbar/hover_track"),0,7,0,7)
            thumb Frame(kit_asset("scrollbar/idle_thumb"),0,7,0,7)
            hover_thumb Frame(kit_asset("scrollbar/hover_thumb"),0,7,0,7)
            unscrollable "hide"

screen about():
    tag menu
    use game_menu("About"):
        vbox:
            pos (540,198)
            spacing 30
            text config.name id "kit_about_title" font FONT_BUTTON bold True size 60 color kit_color("text.heading") xsize 1290
            text ("Version " + config.version) id "kit_about_version" font FONT_BODY size 30 color kit_color("text.default")
            text "Free Ren'Py Horror GUI Kit" id "kit_about_edition" font FONT_BODY size 30 color kit_color("text.default")
            text "Made with Ren'Py." font FONT_BODY size 30 color kit_color("text.default")

screen help():
    tag menu
    default device = "Keyboard"
    use game_menu("Help"):
        hbox:
            pos (540,198)
            spacing 30
            for label in ("Keyboard","Mouse","Gamepad"):
                textbutton label action SetScreenVariable("device",label) text_font FONT_BUTTON text_size 30 text_color kit_color("text.quiet") text_selected_color kit_color("text.default") selected (device == label)
        vbox:
            pos (540,270)
            spacing 30
            if device == "Keyboard":
                for key, description in (("Enter / Space","Advance dialogue or activate a control."),("Arrow keys","Move focus between controls."),("Escape","Open or close the game menu."),("Ctrl / Tab","Hold to skip / toggle skipping."),("Page Up / Page Down","Roll back / roll forward."),("H / S","Hide the interface / take a screenshot."),("A / Q on save pages","Automatic saves / quick saves.")):
                    hbox:
                        spacing 30
                        text key font FONT_BUTTON size 30 color kit_color("text.default") xsize 360
                        text description font FONT_BODY size 28 color kit_color("text.default") xsize 960
            elif device == "Mouse":
                for key, description in (("Left click","Advance dialogue or activate a control."),("Right click","Open or close the game menu."),("Wheel up / down","Roll back / scroll history.")):
                    hbox:
                        spacing 30
                        text key font FONT_BUTTON size 30 color kit_color("text.default") xsize 360
                        text description font FONT_BODY size 28 color kit_color("text.default") xsize 960
            else:
                for key, description in (("D-pad / left stick","Move focus."),("A / bottom button","Activate a control."),("B / right button","Return or open the game menu.")):
                    hbox:
                        spacing 30
                        text key font FONT_BUTTON size 30 color kit_color("text.default") xsize 360
                        text description font FONT_BODY size 28 color kit_color("text.default") xsize 960

screen confirm(message,yes_action,no_action):
    modal True
    zorder 200
    add kit_asset("overlay/confirm")
    add kit_asset("frame") pos (492,312)
    text message font FONT_BODY size 36 color kit_color("text.default") xsize 720 xalign 0.5 ypos 432 text_align 0.5
    fixed:
        pos (636,600)
        xysize (300,72)
        use kit_button("Quit" if "quit" in message.lower() else "Yes",yes_action,idname="confirm_yes")
    fixed:
        pos (984,600)
        xysize (300,72)
        use kit_button("Keep playing" if "quit" in message.lower() else "No",no_action,idname="confirm_no")
    key "game_menu" action no_action

screen input(prompt):
    add kit_asset("textbox") pos (12,642)
    text prompt font FONT_BODY size 36 color kit_color("text.default") pos (150,750)
    input id "input" font FONT_BODY size 36 color kit_color("text.default") pos (150,825) xsize 1400
    text "Press Enter to continue" font FONT_CAPTION size 21 color kit_color("text.quiet") pos (150,915)

screen nvl(dialogue,items=None):
    add kit_art("dialogue")
    add Frame(kit_asset("frame"),240,144,240,144) pos (60,60) xysize (1800,960)
    vbox:
        pos (150,150)
        spacing 30
        for entry in dialogue:
            window:
                id entry.window_id
                background None
                vbox:
                    spacing 12
                    if entry.who is not None:
                        text entry.who id entry.who_id font FONT_BUTTON size 30 bold True color kit_color("text.default")
                    text entry.what id entry.what_id font FONT_BODY size 30 line_spacing 6 color kit_color("text.default") xsize 1600
    if items:
        vbox:
            pos (600,720)
            spacing 36
            for item in items:
                use kit_button(item.caption,item.action,width=720)


screen kit_components():
    modal True
    zorder 250
    add kit_art("game")
    add kit_asset("overlay/game_menu")
    text "Button states" font FONT_BUTTON bold True size 51 color kit_color("text.heading") pos (540,72)
    for column, kind in enumerate(("filled","prompt","bordered")):
        text kind.title() font FONT_BUTTON bold True size 36 color kit_color("text.heading") pos (540+column*420,198)
        for row, caption in enumerate(("Default","Selected","Disabled")):
            fixed:
                pos (540+column*420,300+row*180)
                xysize (300,72)
                use kit_button(caption, SensitiveIf(False) if row == 2 else NullAction(),width=300,kind=kind,chosen=(row==1),idname=kind+"_"+str(row))
    fixed:
        pos (600,870)
        xysize (720,72)
        use kit_button("Wide choice",NullAction(),width=720,idname="wide_choice")
    fixed:
        pos (90,978)
        xysize (300,72)
        use kit_button("Close",Hide("kit_components"),idname="components_close")
    key "game_menu" action Hide("kit_components")
