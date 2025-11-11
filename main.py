from rectangle import Rectangle
from canvas import Canvas
import numpy as np

canvas = Canvas()

width = input("Size of canvas width: ")
height = input("Size of canvas height: ")
canvas.set_size(int(width), int(height))

while True:
    a = str(input("What would you like to do? "))
    if a.lower() in ['quit','q']:
        print("Thanks for using the rectangle drawer!")
        break

    if a.lower() in ['rectangle','r','rect']:
        x = int(input("X position: "))
        y = int(input("Y position: "))
        width = int(input("Width: "))
        height = int(input("Height: "))
        r = Rectangle(x,y,width, height)
        color_input = input("Enger fill color or use random (r): ")
        if color_input.lower() in ['r','random']:
            color = np.zeros((width, height,3), dtype=np.uint8)
            color[:] = np.random.randint(0,256)
        else:
            color = list(map(int, color_input.split(',')))
            color = np.full((width, height,3), color, dtype=np.uint8)
            print(color)

        r.set_fill(np.array(color, dtype=np.uint8))
        
        x,y = int(r.x), int(r.y)
        canvas.data[x:width,y:height,:] = r.data
        print(f"Rectangle area: {r.area()} px")

    if a.lower() in ['h','help']:
        print("""
            Available commands:
            - draw : Draw a rectangle
            - quit : Exit the program
            - help : Show this help message
        """)
    if a.lower() in ['save','s','done']:
        canvas.save()
        print("Here is your picture!")


canvas.save()