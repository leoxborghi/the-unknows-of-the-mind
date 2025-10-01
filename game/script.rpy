define d = Character("Dott.Corvus")
define a = Character("Aron")
define f = Character("Frederik")
define ma = Character("Mattias")
define mt = Character("Matteo")
define t = Character("TV")
define n = Character("Narrator")
define g = Character("Guard/s")
image black_screen:
    Solid("#000")

label start:
scene black_screen
t "A British university student named Frederik Walker who targeted young couples, cutting off their heads and throwing their bodies into the river"
scene sfondo_dott
show corvus
d "This is my chance to put my plan into action"
scene black_screen
n "Chapter 1: Frederik"
n "creates the plan to kill Frederik so the doctor can use it"
scene sfondo_dott
d "my plan must be perfect"
d "I have several options" 

hide corvus
scene black_screen
menu:
    "option 1: to disguise onselfe as a guard":
        jump guardia_path
    "option 2: exploit your role as a doctor":
        jump dottore_path

show corvus
label guardia_path:
    d"ok i managed to find a guard uniform"
    d"now...."
    d"what do i do?"
    menu:
        "option 1:infiltrate the room belonging to Frederik":
            jump infiltra_cella
        "option 2: have him locked up in solitary confinement":
            jump isolamento_path


show corvus
label dottore_path:
d"using my authoroty will give me a great advantage"
menu:
        "option 1:call him in for a vaccine and inject him with poison":
            jump vaccino_veleno
        "option 2:call him into my office and kill him with a scalpel":
            jump studio_bisturi



show corvus
label infiltra_cella:
d"i can't"
d"they will surely recognize my face"
d"better to have him locked up in solitary confinement"
jump guardia_path2


show corvus

label guardia_path2:
menu:
        "option 2: have him locked up in solitary confinement":
            jump isolamento_path


show corvus

label isolamento_path:
    d "Good idea!"
    d "but..."
    d "I don't know how to put him in isolation"
    d "let's try something else..."
    jump inizio2


label inizio2:
    menu:
        "option 2: exploit your role as a doctor":
            jump dottore_path



label studio_bisturi:
    d"and how do you plan to clean the blood?"
    d"it's not good, something else is better"
    jump vaccino_veleno2

show corvus

label vaccino_veleno2:
    menu:
        "option 1:call him in for a vaccine and inject him with poison":
            jump vaccino_veleno

            show corvus

label vaccino_veleno:
    d "I think it's the best choice, let's do it!"
hide corvus
scene black_screen
n "the next day the doctor calls him into his office..."
scene sfondo_dott
show frederik
f "Hi doctor, let's hurry up please."
hide frederik
show corvus
d "sure, lie down and close your eyes"
hide frederik
hide corvus
scene black_screen
n "..."
scene sfondo_dott
show corvus
d "okay, that's it"
hide corvus
show frederik
f "Doctor, I don't feel well, what did you do..."
hide frederik
show corvus
d"I'm tired of you mentally ill people..."
d"always killing, I'll make you feel what your victims felt"
d"You're the first... but you won't be my last victim."
d"now you die, you suffer..."
hide corvus
scene black_screen       
n"Good job!"
n"chapter 1 completed!"
n"you killed frederik successfully!"
n"chapter 2: Aron Miretti"
scene sfondo_dott
show corvus
d"good job player"
d"thanks to your plan we don't even have to hide the body"
d"the poison will not be detected, he will appear to have died from cardiac arrest"
scene black_screen
hide corvus
n "during the night"
t "A 47-year-old man arrested for several murders, the serial killer was found slaughtering a homeless man and selling his meat in his butcher shop... he will be locked up in Milan prison."
n" the next day"
scene sfondo_dott
show corvus
d"here's my next victim..."
d"It will be more difficult, I can't poison him too"
d"we have to find another way, help me"

show corvus
menu:
    "option 1:stay the night":
        jump night_path
    "option 2:take advantage of accidents":
        jump accidents_path


show corvus
label night_path:
    d"ok I think I can do it"
    d"what do I do now?"
    menu:
        "option 1:suffocate him":
            jump suffocate
        "option 2:stab him":
            jump stab


show corvus
label suffocate:
d"using my authoroty will give me a great advantage"
menu:
        "option 1:with a pillow":
            jump pillow
        "option 2:with hands around the neck":
            jump hand



show corvus
label stab:
d"I risk too much with blood"
d"better something else"
jump stab2

show corvus

label stab2:
menu:
        "option 1 suffocate him":
            jump suffocate


show corvus

label hand:
    d "Good idea!"
    d "but..."
    d "but the marks will remain on his neck"
    d"too risky"
    jump pillow2


label pillow2:
    menu:
        "option 1:with a pillow":
            jump pillow



label pillow:
    d"I also think it's the best choice"
    d"it's time to try"

scene black_screen
hide corvus
n "the hours pass... it becomes night"
scene cella
show corvus
d"I've arrived at Frederik's cell, it's time.."
d"!!!"
d"*notices something*"
d"h-he was supposed to be alone in the cell"
d"they are the two"
d"I don't know what to do"
menu:
    "option 1:continue the mission":
        jump mission
    "option 2:escape":
        jump escape
    
label escape:
d"I have to open the door to go out"
d"*try to open the door*"
d"it's too noisy I risk waking up my cellmate"
d"better if we continue the plan"
jump mission

label mission:
d"better to handcuff him to the bed for safety"
d"let's take the pillow"
hide corvus
show mattias
ma "zzzz"
hide mattias
show aron
a "zzzz"
hide aron 
show corvus
d "they're still sleeping, thank goodness"
d "i can do it"
hide corvus
scene black_screen
n "crow is preparing to suffocate Aron"
n "but while Aron is struggling something happens..."
scene cella
show mattias
mt "!!!!"
mt "WHAT ARE YOU DOING"
mt "I'M GOING TO KILL YOU NOW"
mt "yo, what?"
mt "why am I handcuffed to the bed?"
hide mattias
hide aron
hide corvus
scene black_screen
n"WARNING, THE NEXT CHOICE CHANGES THE ENDING"
menu:
    "option 1:he runs away and leaves Mattias handcuffed":
        jump bad_end
    "option 2:burn the room down and make it look like an accident":
        jump fire


label bad_end:
scene black_screen
hide corvus
n"corvus is preparing to leave, but..."
n"Mattias manages to grab his ankle"
n"and then manages to strangle him, and kills the doctor"
n"BAD END"
n"corvus is dead, you made the wrong choice... try again"
jump fire


label fire:
scene cella
show corvus
d"better to burn everything, I will eliminate evidence and witnesses"
hide Corvus
scene black_screen
n"corvus proceeds"
n" and the next day.."
t"A fire in Milan's prison claimed the lives of two serial killers: Aron Miretti and Mattias Bowen."
n"CONGRATULATIONS PLAYER"
n" you have completed chapter 2!"
n"now... THE FINAL CHAPTER:the ferocity of Matteo Ungaretti"
n"after 2 weeks"
t"Milan prison reopens after fire incident"
t"transferring all the old criminals plus one new one..."
t"Matteo Ungaretti is an arsonist accused of setting fire to a church, killing 36 people."
scene sfondo_dott
show corvus
d"As I thought, everything burned, they found no evidence, good job!"
d"Now let's think about that damned arsonist"
d"I don't have much choice, I only have risky choices available, help me"
menu:
    "options 1:instigate a fight between inmates, and hope he gets killed":
        jump fight
    "option 2:shoot him with a gun stolen from a guard":
        jump gun

label fight:
d"I would risk being killed... better the gun"
label gun:
d"yeah, that's the best choice"
d"when the guard passes by here I steal his gun"
hide corvus
scene black_screen
n"after 1 hour"
scene sfondo_dott
show corvus
d"THERE HI IS"
d"perfect he stopped here in front"
d"I'll take it now..."
hide corvus
g"!!!"
g"HEY WHAT ARE YOU DOING"
scene black_screen
n" the doctor starts running"
n"and the guard chases him"
scene sfondo_dott
show corvus
d"oh shit, I have to look for Matteo"
d"THERE HE IS"
scene cella
d"MATTEO STAY WHERE YOU ARE,DON'T MOVE"
hide corvus
show matteo
ma"!!!"
ma"okay okay, don't shoot"
ma"I'll do whatever you want"
hide matteo
g" Corvus don't do it"
g"you don't have to"
scene black_screen
n"WARNING, THE NEXT CHOICE CHANGES THE ENDING"
scene cella
show corvus
menu:
    "option 1:shoot Matteo, in front of dozens of armed guards":
        jump shoot_matteo
    "option 2:to constitute oneself":
        jump constitute

label shoot_matteo:
hide matteo
scene black_screen
n"BOOM"
n"corvus shot Matteo"
g"SHOT HIM"
n"many shots fly through the air"
n"and hit Corvus"
n"and that same evening..."
t"Mentally ill doctor shoots inmate, then dies after being shot by guards on the spot"
t"linked to the 3 deaths that occurred in the last month in prison"
t"through his diary found in his study..."
t"The doctor called himself a champion of justice, killing those he thought no longer deserved to live for what they did."
n"you chose ending number 2"
n"THE END"



label constitute:
hide matteo
show corvus
d"STOP! Don't shoot!"
d"I give up"
g"handcuff him"
hide corvus
scene black_screen
n"Corvus is arrested, but past murders will never be linked to him"
n"Matteo decided to sue the entire structure, which was closed the following month."
n"you chose ending number 1"
n"THE END"
