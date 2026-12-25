import turtle 
import tkinter as tk

root=tk.Tk()
def rect(hor, ver, color):

    turtle.pensize(2)

    turtle.color(color)
    turtle.begin_fill()

    for i in range(1,3):
        turtle.forward(hor)
        turtle.right(90)
        turtle.forward(ver)
        turtle.right(90)

    turtle.end_fill()
    turtle.penup()
    turtle.speed("slow")
   

   

rect(100,50,"pink")

root.mainloop()
