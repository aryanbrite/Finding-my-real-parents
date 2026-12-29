# Keep `centered` dialogue inside the dialogue box.
#
# Ren'Py's built-in `centered` character draws with what_style "centered_text",
# and that style carries xalign/yalign 0.5 from renpy/common/00style.rpy. The
# kit's say screen places the what text with a plain `xpos 150`, which overrides
# the position but leaves the 0.5 anchor in place, so a centred line ends up
# centred on x=150 and half of it hangs off the left edge of the box.
#
# The dialogue box runs from x 60 to x 1860 (the textbox image sits at x 12 and
# has 48px of transparent padding on each side), so the box centre is x 960.
# Anchoring a line on its middle and offsetting it 810 from the kit's x=150 puts
# it there, at any line length and any window size. Ordinary dialogue is not
# touched: it keeps the kit's x=150 left edge.
init 10:
    style centered_text is say_dialogue:
        xanchor 0.5
        xoffset 810
        yanchor 0.0
        layout "greedy"
