from future.moves import tkinter
import pyfirmata2
from time import sleep

port = 'COM1'
board = pyfirmata2.Arduino(port)
pompa1Pin = board.get_pin('d:5:o')
pompa2Pin = board.get_pin('d:4:o')
pompa3Pin = board.get_pin('d:3:o')
servoPin = board.get_pin('d:2:s')
top = tkinter.Tk()
top.title("YOUR COCKTAIL")
top.minsize(300, 30)
S1 = 0
S2 = 0
S3 = 0
def conversione():
        global S1, S2, S3
        F1 = float(Field1.get())
        S1 = (F1)/27.7
        F2 = float(Field2.get())
        S2 = (F2) / 27.7
        F3 = float(Field3.get())
        S3 = (F3) / 27.7

def onStartButtonPress():
        conversione()
        print("i secondi della pompa1 sono:", S1, "i secondi della pompa2 sono:", S2)
        print("i secondi della pompa3 sono:", S3)
        for angle in range(0, 90, 1):
                servoPin.write(angle)
                sleep(0.015)
        sleep(1)
        print("funziona")
        pompa1Pin.write(1)
        sleep(S1)
        pompa1Pin.write(0)
        sleep(1)
        for angle in range(90, 180, 1):
                servoPin.write(angle)
                sleep(0.015)
        sleep(1)
        pompa2Pin.write(1)
        sleep(S2)
        pompa2Pin.write(0)
        sleep(1)
        for angle in range(180, 0, -1):
                servoPin.write(angle)
                sleep(0.015)
        sleep(1)
        pompa3Pin.write(1)
        sleep(S3)
        pompa3Pin.write(0)
        sleep(1)
        for angle in range(0, 90, 1):
                servoPin.write(angle)
                sleep(0.015)





def OnExitButtonPress():
    top.quit()


Titolo = tkinter.Label(top, text="Drink")
Titolo.grid(column=1, row=0)
Drink1 = tkinter.Button(top, text="Aperol")
Drink1.grid(column=0, row=1,)
Drink2 = tkinter.Button(top, text="Vodka-Lemon")
Drink2.grid(column=1, row=1, padx=20, pady=20)
Drink3 = tkinter.Button(top, text="Gin-Tonic")
Drink3.grid(column=2, row=1, padx=20, pady=20)
Field1 = tkinter.Entry(top, width=15, bd=5)
Field1.grid(column=0, row=2)
Pompa1 = tkinter.Label(top, text="Bott.1")
Pompa1.grid(column=1, row=2)
startButton = tkinter.Button(top, text="Start", command=onStartButtonPress)
startButton.grid(column=2, row=2)
Field2 = tkinter.Entry(top, width=15, bd=5)
Field2.grid(column=0, row=3)
Pompa2 = tkinter.Label(top, text="Bott.2")
Pompa2.grid(column=1, row=3)
Field3 = tkinter.Entry(top, width=15, bd=5)
Field3.grid(column=0, row=4)
Pompa3 = tkinter.Label(top, text="Bott.3")
Pompa3.grid(column=1, row=4)
quitButton = tkinter.Button(top, text="Exit", command=OnExitButtonPress)
quitButton.grid(column=2, row=4)

top.mainloop()
