class Ferrari():
    def type(self):
        print("Ferrari is a sport cars type of brand. ")

    def speed(self):
        print("Ferrari has one of the fastest cars ever in history. ")

    def color(self):
        print("Ferrari has the iconic color red. ")

class BMW():
    def type(self):
        print("BMW is a luxury type car brand. ")

    def speed(self):
        print("BMW is not made for speed, it is more for the comfort and luxury type. ")

    def color(self):
        print("BMW has an iconic color of blue. ")

obj_Ferrari = Ferrari()
obj_BMW = BMW()

for car in (obj_Ferrari,obj_BMW):
    car.type()
    car.speed()
    car.color()

    