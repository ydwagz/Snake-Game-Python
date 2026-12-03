from tkinter import Canvas, Tk


root = Tk()
root.title("Snake Game")
root.geometry("600x600")
root.resizable(False, False)

canvas = Canvas(root, width=600, height=600, bg="white", highlightthickness=0)
canvas.pack()

for position in range(0, 601, 20):
    canvas.create_line(position, 0, position, 600, fill="#d3d3d3")
    canvas.create_line(0, position, 600, position, fill="#d3d3d3")

snake = canvas.create_circle(300, 300, 310, 310, fill="green", outline="green")
snake.pack()

def move_up(event):
    print("Move Up")

def move_down(event):
    print("Move Down")

def move_left(event):
    print("Move Left")

def move_right(event):
    print("Move Right")





root.mainloop()

