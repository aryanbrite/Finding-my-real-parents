# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
image bg firstnight:
    "images/bg firstnight.png"
    xysize (1920, 1080)

image bg nightsky:
    "images/bg nightsky.png"
    xysize (1920, 1080)

image bg hagrid:
    "images/bg_hagrid.png"
    xysize (1920, 1080)


define e = Character("Dumbelldore")
define p = Character("McGonagall")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg firstnight

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory. 

    

    # These display lines of dialogue.
    "One cosy night"
    "Its a little cold and the lights are looking pale yellow"
    "kach kach kach kach"
    "whos this ?"
    show d idle with dissolve
    "an old man..."

    e "unhmmm"
    e "so you are already here miss McGonagall"

    hide d idle with dissolve
    show m idle

    p "why not professor. is that true ? is he really dead ?"

    hide m idle with dissolve
    show d idle with dissolve

    e "well.. thats true.."

    hide d idle with dissolve
    show m idle with dissolve

    p "the dark lord killed by a small infant ? how is that possible."

    hide m idle with dissolve
    show d idle with dissolve

    e "Hmmm i know its hard to belive but certainly, that's the truth. "

    hide d idle with dissolve
    show m idle with dissolve

    p "is this kid really safe here ?"
    p "i was here this whole day professor"
    p "these magloos are really bad..."

    hide m idle with dissolve
    show d idle with dissolve

    e "but this is his own blood.. this is where this kid belongs."
    show d idle at left with dissolve
    show m idle at right with dissolve

    p "but where is he ?"
    e "I used a postal service to parcel him"
    scene bg nightsky
    show hagrid riding at left with dissolve
    show hagrid riding at right with move

    "A giant man arrives on a flying scooter"

    scene bg firstnight

    show d idle at left with dissolve
    show m idle at right with dissolve

    p "Professor do you really trust him?"
    e "I can trust my life on Hagrid"

    menu:
        " "
        "Agree with Professor Dumbledore and move on":
            jump choice1
        "Show a face which says that you are not agreeing.":
            jump choice2

    label choice1:
        p "...."

    label choice2:
        p "...."
    

        

    





    # This ends the game.

    return
