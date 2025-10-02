import math
x = int(input("Введите х: "))
y = int(input("Введите y: "))
z = int(input("Введите z: "))
if abs(z) <= 1:
    beta = math.sqrt(10 * (x**(1/3) + x**(y+2))) * ((math.asin(z))**2 - abs(x-y))
print(f"B = {beta}")
