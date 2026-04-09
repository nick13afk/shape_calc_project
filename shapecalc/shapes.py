import math 
class shape:    #parent
    def __init__(self,x,y):
        self.x=x
        self.y=y
    
class Circle:
    def __init__(self,radius):
        if radius<=0:
            raise ValueError("radius cannot be a negative")
        self.radius=radius  # children
    def area(self):
        return (math.pi*self.radius**2)
    #for a cirle x is going to be radius 


class Rectangle: #children
    def __init__(self, x, y):
        if x<=0 or y <=0:
         raise ValueError ("value can not be negative")
        self.x=x
        self.y=y
    #validates before starting
    def area(self):
        return self.x *self.y

