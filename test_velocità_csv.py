import time
import csv

i = int()  # indice discesa razzo
j = int()  # indice salita razzo
x = 1



LastVelocity = 0

stato = "ground"


LastMeasure = 100000

with open("prova.csv", "w") as f:
    riga = "{}\n".format(stato)

    f.write("----")

with open("log_9.csv", newline="", encoding='utf-8') as csvfile:
    lettore = csv.reader(csvfile, delimiter=',')
    righe = list(lettore)


firstMeasure =  righe[x][1]


while True:

    x = x+1


    listMid = []
    for n in range(0,5):

        x = x+1

        pres = righe[x][1]

        time.sleep(0.01)

        pressure0 = int(round(float(pres), -1) / 10)
        listMid.append(pressure0)

    pressure1 = sorted(listMid)[int(len(listMid) / 2)]

    print("---SENS 1--")

    print(pressure1)
    print(listMid)

    # check discesa
    if pressure1 - LastMeasure == 0:
        i = i + 1
    elif pressure1 == LastMeasure:
        i = i
    else:
        i = 0

    if i == 3 and pressure1 < int(round(float(firstMeasure), -1) / 10) - 100:
        # eventuale modifica
        #Pin(13, Pin.OUT).on()

        j = 0
        stato = "discesa"


    # check salita
    elif pressure1 < LastMeasure:
        j = j + 1
    elif pressure1 == LastMeasure:
        j = j
    else:
        j = 0

    if j == 3:
        stato = "salita"

    print("tempo " + righe[x][0])
    print(str(LastMeasure) + " stato: " + stato)
    print(righe[x][2])
    with open("prova.csv","a") as f:
        riga = "{}\n".format(stato)

        f.write(riga)


    LastMeasure = pressure1
    LastVelocity = pressure1 - LastMeasure
