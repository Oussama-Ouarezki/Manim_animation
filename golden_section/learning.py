class Object:

    def __init__(self,width:int,height:int):
        
        self.width= width
        self.height=height
    def set_width(self,val):
        self.width=val


square=Object(2,3)

square.set_width(5)
print(square.width)

print(square.height)

