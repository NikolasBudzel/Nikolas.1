import tkinter as tk
root = tk.Tk()
canvas = tk.Canvas(root, width=1500,height=800)
canvas.pack()

def stvorec(x,y,d):
    canvas.create_polygon(x,y,x+d,y,x+d,y-d,x,y-d,fill="white",outline="black")
    if d > 2:
        stvorec(x,y,d/3)
        stvorec(x+d/3,y,d/3)
        stvorec(x+2*d/3,y,d/3)
        stvorec(x,y-d/3,d/3)
        stvorec(x+2*d/3,y-d/3,d/3)
        stvorec(x,y-2*d/3,d/3)
        stvorec(x+d/3,y-2*d/3,d/3)
        stvorec(x+2*d/3,y-2*d/3,d/3)


stvorec(0,800,800)
root.mainloop()