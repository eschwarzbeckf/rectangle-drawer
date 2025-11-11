from PIL import Image
import numpy as np

class Canvas:
    def __init__(self, width:int=0, height:int=0):
        self.width = width
        self.height = height
    
    def save(self):
        if self.width == 0 or self.height == 0:
            pass
        image = Image.fromarray(self.data, "RGB")
        image.save("canvas.png")
    
    def set_size(self, width, height):
        self.width = width
        self.height = height
        self.data = np.full((self.height,self.width, 3),255, dtype=np.uint8)
