# Set up your game with Static

Use the interface as supplied. You can set your game title, version, save directory and build identifiers, and supply your own story, backgrounds, characters and gallery images. The [license](LICENSE.txt) prohibits modifying the interface graphics, colors, layout, styling or screen behavior.

The starter uses a 1920 × 1080 virtual canvas and English interface labels. Ren'Py scales it to the game window. Tested with Ren'Py 8.5.3 on Windows.

## Start a game

1. Install the [Ren'Py 8.5.3 SDK](https://www.renpy.org/release/8.5.3) and extract this ZIP.
2. Move `Static-RenPy-GUI` into the projects directory selected in the Ren'Py Launcher. Refresh the list, select the project and choose Launch Project.
3. Replace the sample story in `game/script.rpy`. Keep the `start` label and change or remove references to any sample labels you remove.
4. In `game/gui_kit.rpy`, set `config.name`, `config.version` and `config.save_directory` to values for your game. Pick a unique save directory.

For an existing game, use a copy of the starter and bring your own story, artwork and audio into it. If you integrate the supplied screens into an existing project, include the kit's original interface definitions and assets without changing them. Ren'Py expects a single definition for each standard screen and one call to `gui.init`. Settle conflicts in the game's own code.

## Add your own art

Put the art you own or have permission to use in `game/images`. Keep the interface graphics supplied in `game/gui/static` intact.

In `game/gui_kit.rpy`, `kit_art` supplies your game background. For example, it can return a menu image and a dialogue image from your game:

```renpy
    def kit_art(context="main"):
        image = "images/dialogue.jpg" if context == "dialogue" else "images/menu.jpg"
        return Transform(image, xsize=1920, ysize=1080, fit="cover")
```

Use a 16:9 image to control cropping and keep faces clear of the dialogue box and menu. `kit_actor` supplies your character art. For example:

```renpy
    def kit_actor():
        return Transform("images/character.png", xpos=1150, ypos=72,
                         xsize=720, ysize=1008, fit="contain")
```

In `game/screens.rpy`, supply your gallery images in place of the sample `placeholder` in `kit_gallery_thumb`. Keep the supplied layout and controls. The gallery shows open and locked sample slots.

## Build your game

Set your build name and executable name in `game/release.rpy`. Keep the font notices and any notices required for your other assets. Run Check Script (Lint), test a new game and a saved game, then use Build Distributions in the Ren'Py Launcher.
