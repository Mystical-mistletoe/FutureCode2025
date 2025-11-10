a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))

if a**2 + b**2 == c**2:
    print("прямоугольный")

elif a**2 + b**2 > c**2:
    print("тупоугольный")
elif a**2 + c**2 < b**2:
    print("OТРОВУГОЛЬНЫЙ")
elif a+b <= c or a+c <= b or c+b <= c:
else:
    print("")
