import tkinter as tk
import random
root = tk.Tk()

canvas1 = tk.Canvas(root,width=800, height=300,bg="white")
canvas1.pack()

object1 = canvas1.create_rectangle(100,100,200,200,fill="red",outline="black")#nie su to len zafarbene pixely je to objekt s istym ID
print(object1)#printne nam ID objektu

canvas1.itemconfig(object1, fill="blue")#vieme zmenit vlastonsti objektu
canvas1.itemconfig(object1, outline="black")

print(canvas1.itemcget(object1, "outline"))#vieme zistit vlastnosti objektu

#ak chceme manipulovat s objektom musie poznat jeho ID
def change_color():
    if canvas1.itemcget(object1,"fill") == "blue":
        canvas1.itemconfig(object1,fill="red")
    else:
        canvas1.itemconfig(object1, fill="blue")

button1 = tk.Button(root,text="Click",command=change_color)#tlacidlo
button1.pack()

canvas2 = tk.Canvas(root,width=800, height=300,bg="white")
canvas2.pack()

kruh = canvas2.create_oval(100,100,150,150,fill="red")
canvas2.create_oval(90,90,300,300,fill="blue")
moving_object = 2
suradnica_x = None
suradnica_y = None

def click_function(event):
    # print(f"klikol som na suradniec {event.x}, {event.y}")
    objekty = canvas2.find_overlapping(event.x,event.y,event.x+1,event.y+1)
    # if len(objekty) > 0:
    #     for i in objekty:
    #         canvas2.itemconfig(i,fill="green")
    #         canvas2.move(i,random.randrange(-10,10),random.randrange(-10,10))
    global suradnica_x,suradnica_y
    if moving_object in objekty:
        suradnica_x = event.x
        suradnica_y = event.y
    # print(objekty)
#drag and drop
# - ked kliknem na objekt ulozim do globalnych suradnic x,y mysky

def moving(event):
    global suradnica_x,suradnica_y
    if suradnica_x != None :
        vektor_x = event.x - suradnica_x
        vektor_y = event.y - suradnica_y
        canvas2.move(moving_object,vektor_x,vektor_y)
        suradnica_x = event.x
        suradnica_y = event.y
def stop_moving(event):
    global suradnica_x,suradnica_y
    suradnica_x = None
    suradnica_y =None

canvas2.bind("<Button-1>",click_function)
canvas2.bind("<B1-Motion>",moving)
canvas2.bind("<ButtonRelease-1>",stop_moving)

root.mainloop()