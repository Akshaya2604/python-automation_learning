age=25
print("Age: {} | Type: {}".format(age,type(age)))
height=5.9
print("Height: {} | Type: {}".format(height,type(height)))
favorite_color="blue"
print("Favourite Color: {} | Type: {}".format(favorite_color,type(favorite_color)))




from oops import Calculator

class childCalculator(Calculator):
    def multiply(self):
        return self.firstNum * self.secondNum

ch=childCalculator(11,2)

print(ch.multiply())