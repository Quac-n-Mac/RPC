from tkinter import *
import random

gui = Tk()
gui.geometry("900x500")
gui.config(bg="lightgray")

opts = ["rock", "paper", "scissors"]

def game(player_choice):
    comp_choice = random.choice(opts)
    if player_choice == "rock":
        if comp_choice == "scissors":
            print("Player won")
        elif comp_choice == "paper":
            print("PC Won")


title = Label(gui, text="Rock Paper Scissors", font=("arial", 32), bg="lightgray")
winner = Label(gui, text="Example!!", font=("arial", 16), bg="lightgray", fg="green")

frame = Frame(gui)

options = Label(frame, text="Your options:", font=("arial", 12))
opt1= Button(frame, text="Rock", font=("arial", 12), bg="gray", height=2, width=10, command=lambda:game("rock")) 
opt2= Button(frame, text="Paper", font=("arial", 12), height=2, width=10, command=lambda:game("paper")) 
opt3= Button(frame, text="Scissors", font=("arial", 12),bg="lightgray", height=2, width=10, command=lambda:game("scissors")) 

score_label = Label(frame, text="Score:", font=("arial", 12))

p_selected= Label(frame, text="Your Selected:", font=("arial", 12))
p_score= Label(frame, text="Your Score:", font=("arial", 12))
c_selected= Label(frame, text="PC Selected:", font=("arial", 12))
c_score= Label(frame, text="PC Score:", font=("arial", 12))

empt = Label(frame, text="\n\n\n\n\n\n")

title.pack()
winner.pack(pady=30)

options.grid(row=1, column=0)
opt1.grid(pady=10, padx=50, row=2, column=1)
opt2.grid(pady=10,padx=50,row=2, column=2)
opt3.grid(pady=10, padx=50,row=2, column=3)

score_label.grid(row=4, column=0)

empt.grid(row=7, column=0)

p_selected.place(y=140, x=225)
p_score.place(y=140, x=525)
c_selected.place(y=180, x=230)
c_score.place(y=180, x=530)

frame.pack(fill=X)

gui.mainloop()