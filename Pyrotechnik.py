import tkinter as tk
import random


farby = ["green","red","grey","blue","yellow"]

root = tk.Tk()
canvas = tk.Canvas(root,height=400, width=800,bg="white")
canvas.pack()

kable = []

for i,farba in enumerate(farby):
    kable.append(canvas.create_rectangle(100,100+(i)*10,400,100+(i+1)*10,fill=farba))
spravny = random.choice(kable)
print(spravny)
def click_function(event):
    objekt = canvas.find_overlapping(event.x,event.y,event.x+1,event.y+1)
    if spravny in objekt:
        canvas.create_text(250,300,text="Vyhral si!!!",)
cas = 60
timer = canvas.create_text(50,50,text=cas)
def countdown():
    global cas
    canvas.itemconfig(timer,text=cas)
    cas -= 1
    if cas >=0:
        canvas.after(500,countdown)

canvas.bind("<Button-1>",click_function)
countdown()

root.mainloop()