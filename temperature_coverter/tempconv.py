from tkinter import*

def convert_fahr():
    words=fbtext.get()
    ftemp=float(words)
    celbox.delete(0,END)
    celbox.insert(0,'%.2f' %(tocel(ftemp)))
    kelbox.delete(0,END)
    kelbox.insert(0,'%.2f' %(tokel(tocel(ftemp))))
    return
def convert_cel():
    words=cbtext.get()
    ctemp=float(words)
    fahrbox.delete(0,END)
    fahrbox.insert(0,'%.2f' %(tofahr(ctemp)))
    kelbox.delete(0,END)
    kelbox.insert(0,'%.2f' %(tokel(ctemp)))

def convert_kel():
    words=kbtext.get()
    ktemp=float(words)
    fahrbox.delete(0,END)
    fahrbox.insert(0,'%.2f' %(tofahr(ktoc(ktemp))))
    celbox.delete(0,END)
    celbox.insert(0,'%.2f' %(ktoc(ktemp)))

def tocel(fahr):
    return (fahr-32)* 5.0/9.0
def tofahr(cel):
    return cel* 9.0/5.0 +32
def ktoc(kel):
    return kel - 273.15
def tokel(cel):
    return cel+273.15

##main
w=Tk()
w.title("my temperature converter")
w.config(bg="lavender")
#labels
fahrlabel=Label(w,text="Fahrenheit", bg="thistle")
fahrlabel.grid(row=0, column=0, padx= 5, pady=5,sticky=E)

cellabel=Label(w,text="Celcius", bg="thistle")
cellabel.grid(row=1, column=0, padx= 5, pady=5,sticky=E)

kellabel=Label(w,text="Kelvin", bg="thistle")
kellabel.grid(row=2, column=0, padx= 5, pady=5,sticky=E)

#horizontally adjacent text entry boxes
fbtext=StringVar()
fbtext.set('')
fahrbox=Entry(w,textvariable=fbtext)
fahrbox.grid(row=0, column=1, padx=5,pady=5)

cbtext=StringVar()
cbtext.set('')
celbox=Entry(w,textvariable=cbtext)
celbox.grid(row=1, column=1, padx=5,pady=5)

kbtext=StringVar()
kbtext.set('')
kelbox=Entry(w,textvariable=kbtext)
kelbox.grid(row=2, column=1, padx=5,pady=5)

#Go button & functionality
fgobutton=Button(w, text='Go', command=convert_fahr,bg="misty rose")
fgobutton.grid(row=0, column=2, padx=5,pady=5, sticky=N+S+E+W)

cgobutton=Button(w, text='Go', command=convert_cel ,bg="misty rose")
cgobutton.grid(row=1, column=2, padx=5,pady=5, sticky=N+S+E+W)

kgobutton=Button(w, text='Go', command=convert_kel ,bg="misty rose")
kgobutton.grid(row=2, column=2, padx=5,pady=5, sticky=N+S+E+W)

#exit button
exitbutton = Button(w,text='Exit',command=quit ,bg="misty rose")
exitbutton.grid(row=3, column=2, padx=5, pady=5)
w.mainloop()