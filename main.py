import turtle
import colorsys
import tkinter as tk
from tkinter import messagebox

# ==========================================
# Project: Geometric Turtle Art Gallery
# Author: Mobina Keshvari
# Description: A combination of Turtle graphics 
# and Tkinter GUI to create algorithmic art.
# ==========================================

def draw_spirograph():
    """Draws a colorful spirograph pattern using colorsys and turtle"""
    screen = turtle.Screen()
    screen.setup(width=800, height=600)
    screen.bgcolor("black")
    screen.title("Spirograph Pattern")
    
    t = turtle.Turtle()
    t.speed(0)
    t.pensize(2)
    turtle.tracer(100) # Speeds up drawing
    turtle.hideturtle()
    
    hue = 0.7
    for j in range(100):
        color = colorsys.hsv_to_rgb(hue, 1, 1)
        hue += 0.005
        t.pencolor(color)
        
        for i in range(4):
            t.forward(150)
            t.left(90)
        
        t.goto(8, 8)
        t.right(188)
        
    # Close window after clicking
    screen.exitonclick()
    screen.clear()

def draw_heart():
    """Draws a heart shape using turtle graphics"""
    screen = turtle.Screen()
    screen.setup(width=600, height=600)
    screen.bgcolor("#990000")
    screen.title("Heart Drawing")
    
    t = turtle.Turtle()
    t.speed(5)
    t.pensize(5)
    t.color("white")
    
    t.penup()
    t.goto(0, 50)
    t.pendown()
    
    # Draw left curve
    t.left(140)
    t.forward(113)
    
    # Draw top curves
    for i in range(200):
        t.right(1)
        t.forward(1)
        
    t.left(120)
    
    for i in range(200):
        t.right(1)
        t.forward(1)
        
    t.forward(112)
    
    # Close window after clicking
    screen.exitonclick()
    screen.clear()

def open_main_menu():
    """Creates the Tkinter GUI menu"""
    root = tk.Tk()
    root.title("Mobina's Art Gallery")
    root.geometry("400x300")
    root.configure(bg="#1e1e1e")
    
    label = tk.Label(root, text="Welcome to the Art Gallery", 
                     font=("Helvetica", 16, "bold"), fg="white", bg="#1e1e1e")
    label.pack(pady=20)
    
    btn_spiro = tk.Button(root, text="Draw Spirograph", font=("Helvetica", 12), 
                          bg="#4CAF50", fg="white", command=draw_spirograph)
    btn_spiro.pack(pady=10, fill="x", padx=50)
    
    btn_heart = tk.Button(root, text="Draw Heart", font=("Helvetica", 12), 
                          bg="#E91E63", fg="white", command=draw_heart)
    btn_heart.pack(pady=10, fill="x", padx=50)
    
    btn_exit = tk.Button(root, text="Exit", font=("Helvetica", 12), 
                         bg="#f44336", fg="white", command=root.quit)
    btn_exit.pack(pady=20, fill="x", padx=50)
    
    root.mainloop()

if __name__ == "__main__":
    print("Starting the Art Gallery...")
    open_main_menu()
