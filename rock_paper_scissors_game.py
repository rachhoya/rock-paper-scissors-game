from tkinter import *
import random

window=Tk()
window.geometry("700x300")
window.title("rock paper scissors game")

computer_score=0
player_score=0

options=["Rock","Paper","Scissors"]

def computer_wins():
    global computer_score,player_score
    computer_score+=1
    start.config(text="Computer Wins!")
    cscore.config(text="Computer Score:"+ str(computer_score))
    uscore.config(text="Player score:"+ str(player_score))








name=Label(window,text="Rock Paper Scissors",font=("Arial",20),fg="grey")
name.pack()

start=Label(window,text="Let's start the game",font=("Arial",16),fg="green")
start.pack()

frame=Frame(window)
frame.pack()

options=Label(frame,text="Your options",font=("Arial",14),fg="blue")
options.grid(row=0,column=0,pady=8)

rock=Button(frame,text="Rock",bg="pink",relief="raised",width=15,pady=5)
rock.grid(row=1,column=1,padx=8,pady=5)

paper=Button(frame,text="Paper",bg="pink",relief="raised",width=15,pady=5)
paper.grid(row=1,column=2,padx=8,pady=5)

scissors=Button(frame,text="Scissors",bg="pink",relief="raised",width=15,pady=5)
scissors.grid(row=1,column=3,padx=8,pady=5)

score=Label(frame,text="Score",font=("Arial",14),fg="blue")
score.grid(row=2,column=0,pady=8)

uselect=Label(frame,text="You selected:",font=("Arial",14))
uselect.grid(row=3,column=1,pady=5)

cselect=Label(frame,text="Computer selected:",font=("Arial",14))
cselect.grid(row=4,column=1,pady=5)

uscore=Label(frame,text="PLayer score:",font=("Arial",14))
uscore.grid(row=3,column=2,pady=5)

cscore=Label(frame,text="Computer's score:",font=("Arial",14))
cscore.grid(row=4,column=2,pady=5,padx=(50,0))



window.mainloop()