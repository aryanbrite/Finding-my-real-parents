# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
image bg firstnight:
    "images/bg firstnight.png"
    xysize (1920, 1080)

image bg nightsky:
    "images/bg nightsky.png"
    xysize (1920, 1080)

image bg galexy:
    "images/bg galexy.png"
    xysize (1920, 1080)

image bg hagrid:
    "images/bg_hagrid.png"
    xysize (1920, 1080)

image bg bloack:
    "images/bg black.png"
    xysize (1920, 1080)


define e = Character("Dumbelldore")
define p = Character("McGonagall")
define h = Character("Hagrid")
define ron = Character("Ron")
define harry = Character("Harry (You)")
define hat = Character("Sorting Hat")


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
    show d idle with Dissolve(0.3)
    "an old man..."

    e "unhmmm"
    e "so you are already here miss McGonagall"

    hide d idle with Dissolve(0.1)
    show m idle with Dissolve(0.1)

    p "why not professor. is that true ? is he really dead ?"

    hide m idle with Dissolve(0.1)
    show d idle with Dissolve(0.1)

    e "well.. thats true.."

    hide d idle with Dissolve(0.1)
    show m idle with Dissolve(0.1)

    p "the dark lord killed by a small infant ? how is that possible"

    hide m idle with Dissolve(0.1)
    show d idle with Dissolve(0.1)

    e "Hmmm i know its hard to belive but certainly, that's the truth"

    hide d idle with Dissolve(0.1)
    show m idle with Dissolve(0.1)

    p "is this kid really safe here ?"
    p "i was here this whole day professor"
    p "these magloos are really bad..."

    hide m idle with Dissolve(0.1)
    show d idle with Dissolve(0.1)

    e "but this is his own blood.. this is where this kid belongs"
    show d idle at left with Dissolve(0.1)
    show m idle at right with Dissolve(0.1)

    p "but where is he ?"
    e "I used a postal service to parcel him"
    scene bg nightsky
    show hagrid riding at left with Dissolve(0.1)
    show hagrid riding at right with MoveTransition(1)

    "A giant man arrives on a flying scooter"

    scene bg firstnight

    show d idle at left with Dissolve(0.3)
    show m idle at right with Dissolve(0.3)

    p "Professor do you really trust him?"
    e "I can trust my life on Hagrid"

    menu:
        " "
        "Agree with Professor Dumbledore and move on":
            jump choice1
        "Show a face which says that you are not agreeing":
            jump choice2

    label choice1:
        p "...."
        p "Have you tried the new Cockroach candy?"
        jump thingmenu

    label choice2:
        p "...."
        p "Have you tried the new Cockroach candy?"
        p "OH look Hagrid is already here"
        jump thingmenu

    label thingmenu:
        menu:
            "Professor McGonagall"
            "Oh, I wonder who was stealing those from my desk":
                jump hilol1
            "No, I'm sure that Douglys makes the best Phoenix candy":
                jump hilol1
    
    label hilol1:
        show d idle with Dissolve(0.1)
        p "Unnn.. OH haryy"
        show d idle at left with MoveTransition(0.2)
        show m idle with Dissolve(0.1)
        e "This Kid is going to a great Wizard"
        show hagrid mom with Dissolve(0.1)
        h "I'll miss you a lottttt"
        p "No no no Hagrid. don't cry its gonna be just a few years."
        scene bg galexy
        show harry infant with dissolve
        e "I have written everything in this letter"

        hide harry infant with dissolve

"That night, Dumbledore cast a spell on the house of Harry Potter to keep him safe from all of his enemies."
"He told about this protection to his aunt in the letter and explicitly mentioned that this boy should not leave this home."
"Otherwise, it won't be safe for him."

label intro:
    scene bg galexy
    play music "audio/harry_potter.mp3"
    pause 4.0
    show hp logo with Dissolve(1.5)
    pause 7.0

    hide hp logo with Dissolve(1)
    scene bg black

    centered "{size=+20}8 years later{/size}"

    centered "{size=+10}Harry now lives with their aunt and uncle{/size}"

    centered "{size=+10}and their son Dudley{/size}"
    centered "{size=+10}his life is miserable with them{/size}"
    centered "{size=+10}you dont really wanna live there but you dont have any other option{/size}"
    centered "{size=+10}you are trying to find who your parents really are{/size}"
    centered "{size=+10}you are a little different{/size}"
    centered "{size=+10}these qustions are so frustating for you{/size}"
    centered "{size=+10}do you really wanna know the answers ?{/size}"

    scene bg galexy

    menu:
        "Yes":
            jump hg
        "Yes":
            jump hg
        "Yes":
            jump hg
        "Yes":
            jump hg
        "Yes":
            jump hg
    
label hg:
    scene bg sadharry
    "You are serving everyone breakfast"
    "They dont really like you"
    "Dudley bullied you today as well"

    scene bg galexy

    menu:
        "what will you do ?"
        "run away go find your parents":
            jump runaway
        "i dont really have any other option":
            jump stay

label runaway:
    scene bg galexy
    pause 1.0
    show time toleave with Dissolve(0.4)
    menu:
        "leave":
            harry "Lets go.."

            scene bg itsraining
            harry "Itss. Itss.. raining.."
            harry "Should I go back ?"
            menu: 
                "I think I should wait and go back..":
                    jump stay
                "Nooo !! I cant bare this anymore. I wont get this oppertunity to run away !":
                    scene time toleavezoom1 with dissolve
                    "Run !"
                    scene time toleavezoom2 with dissolve
                    "Run !!"
                    "Its a really rainy weather"
                    scene time toleavezoom3 with dissolve
                    "Run !!!"
                    scene bg black with dissolve
                    centered "{size=+20}.....{/size}"
                    scene bg runsee with dissolve
                    "Finally! Finally!"
                    scene bg phonebooth with dissolve
                    "Breathing heavily"
                    "The rain is calm now"
                    scene bg dialer
                    harry "I have some coins in my pocket"
                    harry "Will this work ?"
                    menu: 
                        "Lets take the bet I wanna find my parents":
                            jump call

                        "Maybe not":
                                "Am I really sure ?"
                                scene bg list with dissolve
                                "I wont get this chance again. I have the entire list of all the potters in the city"
                                menu:
                                    "Lets do it":
                                        jump call
                                    "Lets go back :(":
                                        jump stay



                    ""
                    
                    
            
        "I think I should wait...":
            jump stay
        

label stay:
    scene bg harrysitting with dissolve
    "Another morning"
    "Takes long breath"
    harry "where are they.."
    harry "who am i ??"
    "The grass started shaking"
    harry "what is happening ?"
    scene bg black with dissolve
    centered "{size=+10}next day...{/size}"
    jump letterday


label call:
    scene bg dialer with dissolve
    scene bg list with dissolve
    "Lets start with the first one"
    scene bg black with dissolve
    centered "{size=+10}...{/size}"
    centered "{size=+10}Stranger: Hello...{/size}"
    centered "{size=+10}Hey !!{/size}"
    centered "{size=+10}un.. Do you know anything about James Potter ?{/size}"
    centered "{size=+10}Stranger: No. Sorry who is this ?{/size}"
    centered "{size=+10}I am looking for my parents. I know this is insane but maybe do you know anything about Lilly Potter ?{/size}"
    centered "{size=+10}few moments later..{/size}"
    pause 4.0
    centered "{size=+10}Oh okay.. Yehh.{/size}"
    centered "{size=+10}Sorry, No No its fine{/size}"
    scene bg list with dissolve
    harry "I called 40 percent of the Potters in the town."
    harry "No success. "
    scene bg dialer with dissolve
    harry "Shitttt"
    harry "Mom, Dad.. Where are you ?"
    harry "lets go back"
    scene bg black with dissolve
    jump stay
    return

label letterday:
    scene bg galexy with dissolve
    show harry letter with Dissolve(0.3)
    pause(2)
    harry "Who is writing a letter addressed to me?"
    harry "Let's open this..."
    scene bg black with dissolve
    centered "{size=+10}
HOGWARTS SCHOOL of WITCHCRAFT and WIZARDRY \n

Headmaster: Albus Dumbledore\n

Dear Mr Potter,\n

We are pleased to inform you that you have been accepted at Hogwarts School of Witchcraft and Wizardry.\n

Please find enclosed a list of all necessary books and equipment.\n

Term begins on 1 September.\n

Yours sincerely,\n

Minerva McGonagall\n
Deputy Headmistress\n
{/size}"


harry "what ?"
harry "is this a joke?"

centered "{size=+10}After this, Hagrid came back to take Harry. It was a long story, but Harry got to know that he is actually a wizard from the wizarding world, and the story continues in the wizarding world. at Hogwarts {/size}"
scene bg hogwarts
"This is Hogwarts"
"The School of Magic"

scene bg hbg with dissolve
show m idle at left with Dissolve(0.1)
p "welcome to Hogwarts students"
p "Now you all will be sorted into houses"
show harry happy with Dissolve(0.1)
p "So be ready, and best of luck for your first years"
show her sad with Dissolve(0.1)
hide m idle at left with Dissolve(0.1)
show ron smile at left with Dissolve(0.1)
show harry happy at right with Dissolve(0.1)

harry "In which house do I want to go?"

jump question

label question:

    menu:
        "Which house do you want to ask about?"

        "How is Slytherin?":
            ron "It's the place where the darkest wizards come from. Really bad people. They are ambitious and cunning, but you should be careful."

        "How is Gryffindor?":
            ron "My entire family is from Gryffindor. They are brave and smart. It's where people who stand up for what's right belong."

        "How is Hufflepuff?":
            ron "Hufflepuff is full of loyal, patient and hardworking people. They're always there for their friends."

        "How is Ravenclaw?":
            ron "Ravenclaw is for the clever ones. They're intelligent, curious and love learning new things."

    menu:
        "Do you want to ask me anything else?"

        "Yes, I have more questions.":
            jump question

        "No, I'm done.":
            ron "Alright! Let's hope you get into a good house!"
            jump andar
label andar:
    hide her sad
    hide ron smile at left
    hide harry happy at right
    scene bg hbg with dissolve
    show m idle with Dissolve(0.1)
    p "Lets get inside"
    hide m idle with Dissolve(0.1)
    scene bg hog with dissolve
    "The Great Hall"
    "You will be sorted into a house"
    "The sorting hat will sort you into the house"
    show harry hat with Dissolve(0.1)
    hat "Hmmmm..."
    hat "Brilliant boy"
    hat "You have that potential"
    hat "This is a little hard for me"
    harry "please don't be Slytherin"
    harry "please don't be Slytherin"
    hat "Not Slytherin?"
    harry "Slytherin has everything that you need to become successful"
    harry "please don't be Slytherin"
    hat "ok thenn.."
    harry "Gryffindor !!!"
    hide harry hat with Dissolve(0.1)
    scene bg hgdinner with dissolve
    "You are having the most delicious dinner of your life"
    scene bg hog with dissolve
    show d idle with Dissolve(0.1)
    e "Your house captains will lead you towards your door"
    hide d idle with Dissolve(0.1)
    scene bg black with dissolve

    centered "{size=+10}And that is how Harry Potter lived his long life inside the wizarding world{/size}"
    centered "{size=+10}Part 2 coming soon{/size}"
    centered "{size=+10}Directed by Aryan Brite{/size}"
    centered "{size=+10}Lead producer Aryan Brite{/size}"
    centered "{size=+10}Fan-made fiction story{/size}"
    centered "{size=+10}All the copyright of the Wizarding World is reserved to J.K. Rowling and Warner Bros{/size}"
    centered "{size=+10}All the copyright of the Wizarding World is reserved to J.K. Rowling and Warner Bros{/size}"
    centered "{size=+10}Thank you for playing{/size}"
    centered "{size=+10}Made with love by an indie developer, Aryan Brite{/size}"

