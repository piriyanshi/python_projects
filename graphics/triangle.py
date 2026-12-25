import turtle 
import tkinter as tk

root=tk.Tk()
turtle.color("red")
turtle.shape("turtle")

for i in range(3):
    turtle.forward(100)
    turtle.left(120)
turtle.speed("slow")

root.mainloop()
