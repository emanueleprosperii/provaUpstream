from machine import Pin, I2C
from utime import sleep
from bmp280 import *
import time


i = int() #indice discesa razzo
j = int() #indice salita razzo

stato = "ground"

list = []

LastMeasure = 100000


i2c = I2C(0,scl=Pin(1),sda=Pin(0))
    #i2c1 = I2C(0,scl=Pin(5),sda=Pin(4))


bmp = BMP280(i2c)
    #bmp1 = BMP280(i2c1)


while True:
 


    
    listMid = []
    for n in range(0,6):
        
       time.sleep(0.05)
 
       pressure0 = int(round(bmp.pressure,-1)/10)
       listMid.append(pressure0)
       
       
       
    pressure1 = sorted(listMid)[int(len(listMid)/2)]
       
    print("---SENS 1--")
    
     
    print(pressure1)
    print(listMid)
    
    
  #check discesa  
    if pressure1 > LastMeasure:
        i = i + 1
    elif pressure1 == LastMeasure:
        i = i
    else:
        i = 0
        
    if i == 3:
        Pin("LED", Pin.OUT).toggle()
        stato = "discesa"


  #check salita
    elif pressure1 < LastMeasure:     
        j = j + 1
    elif pressure1 == LastMeasure:
        j = j 
    else: 
        j = 0
    
    if j == 3:
        
        stato = "salita"
        
        
    print("i =" + str(i))
    print("j =" + str(j))
    print(str(LastMeasure) + " stato: " + stato)
        
    LastMeasure = pressure1
