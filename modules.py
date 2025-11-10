#from time import ctime as ct
#import time
from time import *
from random import *
from turtle import *

#date = time.ctime()
#date = ctime()
#print(date)
bgcolor("black") #fonovii chet
color("white") #linii
width(5) #dhirina linii
start = time()
l = 100 #dlina linii
c = 60 #ygol povorota
for i in range(6):
    forward(l)
    right(c)
finish = time()
print(finish - start)
exitonclick() #dont close window (click)