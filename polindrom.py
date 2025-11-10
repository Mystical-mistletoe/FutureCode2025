text = input("ввести строку для опознания палиндрома")

text = text.lower()
text= text.replace(" ", "")

reverse_string = text[::-1]

if reverse_string == text:
    print("палиндром")
else:
    print("не палиндром")