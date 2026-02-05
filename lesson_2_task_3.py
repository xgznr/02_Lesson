import math

def square(side):
    return math.ceil(float (side)) **2

side = input("Введите сторону квадрата: ")

print(f"Площадь квадрата: {square(side)}")