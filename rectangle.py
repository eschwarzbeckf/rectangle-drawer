import numpy as np
from PIL import Image
class Rectangle:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.data = np.zeros((height, width, 3), dtype=np.uint8)
        self.filename = 'rectangle.png'

    def area(self):
        return self.width * self.height
    
    def set_border(self):
        self.data[-1, -1, -1] = 0
    
    def set_fill(self, color:np.ndarray):
        self.data = color
        self.set_border()

    def create_image(self):
        img = Image.fromarray(self.data, 'RGB')
        img.save("Rectangle.png")
        
