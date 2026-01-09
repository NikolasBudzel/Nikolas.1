import tkinter as tk
root = tk.Tk()
canvas = tk.Canvas(root, width=1500,height=800)
canvas.pack()

def trojuholnik (x,y,d):
    canvas.create_polygon(x,y,x+d,y,x+(d/2),y-(3**0.5)*(d/2),fill="white",outline="black")
    if d > 1:
        trojuholnik(x,y,d/2)
        trojuholnik(x+(d/2),y,(d/2))
        trojuholnik(x+(d/4),y-(3**0.5)*d/4,d/2)

trojuholnik(0,800,900)
root.mainloop()