import tkinter as tk
root = tk.Tk()
canvas = tk.Canvas(root,width=1200,height=600)
canvas.pack()

class Segment:
    #m_s ===> mensia strana
    #v_s ===> vacsia strana
    def __init__(self,x,y,a,b,farba,canvas): # tie podtrzitka su konstruktor - metoda ktora sa vyuziva pri konstruovani instancie s1 = Segment()
        self.canvas = canvas
        self.x = x
        self.y = y
        self.a = a
        self.b = b
        self.farba = farba
    def kresli(self):
        self.id = self.canvas.create_rectangle(self.x,self.y,self.x+self.a,self.y+self.b,fill=self.farba)
    def on(self):
        self.canvas.itemconfig(self.id,state="normal")
    def off(self):
        self.canvas.itemconfig(self.id,state="hidden")

class Cislica:
    def __init__(self,x,y,v_s,m_s,farba,canvas):
        self.parts = []
        self.parts.append(Segment(x+m_s,y,v_s,m_s,farba,canvas))
        self.parts.append(Segment(x+m_s+v_s,y+m_s,m_s,v_s,farba,canvas))
        self.parts.append(Segment(x+m_s,y+v_s+m_s,v_s,m_s,farba,canvas))
        self.parts.append(Segment(x,y+m_s,m_s,v_s,farba,canvas))
        self.parts.append(Segment(x+v_s+m_s,y+v_s+2*m_s,m_s,v_s,farba,canvas))
        self.parts.append(Segment(x+m_s,y+2*m_s+2*v_s,v_s,m_s,farba,canvas))
        self.parts.append(Segment(x,y+v_s+2*m_s,m_s,v_s,farba,canvas))

    def kresli(self):
        for part in self.parts:
            part.kresli()

    def on(self):
        for part in self.parts:
            part.on()

    def off(self):
        for part in self.parts:
            part.off()

    def zobraz(self,cislo):
        if cislo == 1:
            self.off()
            self.parts[1].on()
            self.parts[4].on()
        if cislo == 2:
            self.on()
            self.parts[3].off()
            self.parts[4].off()
        if cislo == 3:
            self.on()
            self.parts[3].off()
            self.parts[6].off()
        if cislo == 4:
            self.on()
            self.parts[6].off()
            self.parts[5].off()
            self.parts[0].off()
        if cislo == 5:
            self.on()
            self.parts[1].off()
            self.parts[6].off()
        if cislo == 6:
            self.on()
            self.parts[1].off()
        if cislo == 7:
            self.on()
            self.parts[3].off()
            self.parts[2].off()
            self.parts[6].off()
            self.parts[5].off()
        if cislo == 8:
            self.on()
        if cislo == 9:
            self.on()
            self.parts[6].off()
        if cislo == 0:
            self.on()
            self.parts[2].off()
import datetime
class Display:
    def __init__(self,x,y,v_s,m_s,farba,offset,canvas):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.m_s = m_s
        self.v_s = v_s
        self.farba = farba
        self.offset = offset

        self.cislice = []
        self.cislice.append(Cislica(x,y,v_s,m_s,farba,self.canvas))
        self.cislice.append(Cislica(x+offset,y,v_s,m_s,farba,self.canvas))
        self.cislice.append(Cislica(x+3*offset,y,v_s,m_s,farba,self.canvas))
        self.cislice.append(Cislica(x+4*offset,y,v_s,m_s,farba,self.canvas))
        self.cislice.append(Cislica(x+5*offset,y+m_s+v_s,v_s//2,m_s//2,farba,self.canvas))
        self.cislice.append(Cislica(x+5.5*offset,y+v_s+m_s,v_s//2,m_s//2,farba,self.canvas))
        for cislo in self.cislice:
            cislo.kresli()

    def do(self):
        #1. dostan aktualny cas
        #2. rozparsuj aktualny cas, tak aby si vedel prvu cifru poslat do prveho cisla   seflf.cislice[0].zobraz(c)
        #3. zavolaj ma cez canvas.after(1000ms,self.do())
        hour = datetime.datetime.now().hour
        minute = datetime.datetime.now().minute
        second = datetime.datetime.now().second
        self.cislice[0].zobraz(hour//10)
        self.cislice[1].zobraz(hour%10)
        self.cislice[2].zobraz(minute//10)
        self.cislice[3].zobraz(minute%10)
        self.cislice[4].zobraz(second//10)
        self.cislice[5].zobraz(second%10)
        canvas.after(1000,self.do)

#s1 = Cislica(100,100,100,20,"blue",canvas)
#s1.kresli()
#s1.zobraz(5)
display = Display(100,100,100,20,"blue",160,canvas)
display.do()

display_1 = Display(200,300,50,10,"red",100,canvas)
display_1.do()
0
root.mainloop()