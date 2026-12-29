# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
image bg firstnight:
    "images/bg firstnight.png"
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

    scene bg start

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory. 

    

    # These display lines of dialogue.
    "One cosy night"
    "Its a little cold and the lights are looking pale yellow"
    "kach kach kach kach"
    "whos this ?"
    show d idle
    "a old man..."

    e "unhmmm"
    e "so you are already here miss McGonagall"

    hide d idle
    show m idle

    p "why not professor. is that true ? is he really dead ?"

    hide m idle
    show d idle

    e "well.. thats true.."

    hide d idle
    show m idle

    p "the dark lord killed by a small infant ? how is that possible."

    hide m idle
    show d idle

    e "Hmmm i know its hard to belive but certainly, that's the truth. "

    hide d idle
    show m idle

    p "is this kid really safe here ?"
    p "i was here this whole day professor"
    p "these magloos are really bad..."

    hide m idle
    show d idle

    e "but this is his own blood.. this is where this kid belongs."
    show d idle at left
    show m idle at right

    p "but where is he ?"
    e "I used a postal service to parcel him"
    scene bg hagrid

    "A giant man arrives on a flying scooter"

    scene bg firstnight

    show d idle at left
    show m idle at right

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
