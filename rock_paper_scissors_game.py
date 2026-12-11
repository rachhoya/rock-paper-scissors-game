from tkinter import *
import random

window=Tk()
window.geometry("700x300")
window.title("rock paper scissors game")

computer_score=0
player_score=0


def computer_wins():
    global computer_score,player_score
    computer_score+=1
    start.config(text="Computer Wins!")
    cscore.config(text="Computer Score:"+ str(computer_score))
    uscore.config(text="Player Score:"+ str(player_score))

def player_wins():
    global computer_score,player_score
    player_score+=1
    start.config(text="Player Wins!")
    cscore.config(text="Computer Score:"+ str(computer_score))
    uscore.config(text="Player Score:"+ str(player_score))

def tie():
    global computer_score,player_score
    start.config(text="Tie!")
    cscore.config(text="Computer Score:"+ str(computer_score))
    uscore.config(text="Player Score:"+ str(player_score))

def computer_choice():
    options=["Rock","Paper","Scissors"]
    cchoice=random.choice(options)
    return cchoice

def get_player_choice(player_input):
    global computer_score,player_score
    computer_input=computer_choice()
    
    uselect.config(text="You selected:"+ str(player_input))
    cselect.config(text="Computer selected:"+ str(computer_input))
    if computer_input==player_input:
        tie()
    if computer_input=="Rock" and player_input=="Scissors":
        computer_wins()
    if computer_input=="Rock" and player_input=="Paper":
        player_wins()
    if computer_input=="Paper" and player_input=="Rock":
        computer_wins()
    if computer_input=="Paper" and player_input=="Scissors":
        player_wins()
    if computer_input=="Scissors" and player_input=="Rock":
        player_wins()
    if computer_input=="Scissors" and player_input=="Paper":
        computer_wins()



name=Label(window,text="Rock Paper Scissors",font=("Arial",20),fg="grey")
name.pack()

start=Label(window,text="Let's start the game",font=("Arial",16),fg="green")
start.pack()

frame=Frame(window)
frame.pack()

options=Label(frame,text="Your options",font=("Arial",14),fg="blue")
options.grid(row=0,column=0,pady=8)

rock=Button(frame,text="Rock",bg="pink",relief="raised",width=15,pady=5,command=lambda:get_player_choice("Rock"))
rock.grid(row=1,column=1,padx=8,pady=5)

paper=Button(frame,text="Paper",bg="pink",relief="raised",width=15,pady=5,command=lambda:get_player_choice("Paper"))
paper.grid(row=1,column=2,padx=8,pady=5)

scissors=Button(frame,text="Scissors",bg="pink",relief="raised",width=15,pady=5,command=lambda:get_player_choice("Scissors"))
scissors.grid(row=1,column=3,padx=8,pady=5)

score=Label(frame,text="Score",font=("Arial",14),fg="blue")
score.grid(row=2,column=0,pady=8)

uselect=Label(frame,text="You selected:",font=("Arial",14))
uselect.grid(row=3,column=1,pady=5)

cselect=Label(frame,text="Computer selected:",font=("Arial",14))
cselect.grid(row=4,column=1,pady=5)

uscore=Label(frame,text="Player score:",font=("Arial",14))
uscore.grid(row=3,column=2,pady=5)

cscore=Label(frame,text="Computer's score:",font=("Arial",14))
cscore.grid(row=4,column=2,pady=5,padx=(50,0))



window.mainloop()
