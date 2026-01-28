#Python Alarm Clock

import time
import datetime
import pygame   #for sounds


def setalarm(alarmtime):
    
    print(f"Alarm set for {alarmtime}")
    soundfile="C:\\Users\\USER\\Desktop\\new mac data\\Cash - Mark Karan, Scott Guberman, Angeline Saris, Jeremy Hoenig.mp3"
    isrunning=True

    while isrunning:
        currenttime= datetime.datetime.now().strftime("%H:%M:%S")

        print(currenttime)
        if currenttime==alarmtime:
            print("Wake up!")
            

            pygame.mixer.init() #to initialise the sound constructor
            pygame.mixer.music.load(soundfile) #to load the file
            pygame.mixer.music.play()#to play the sound
            while pygame.mixer.music.get_busy():
                time.sleep(1)
                #this loops helps to terminate the sound file if it finishes or closed prematurely and get busy is a boolean

            isrunning=False

        time.sleep(1) #for showing the countdown type of thing

if __name__=="__main__":
    alarmtime=input("Enter the alrm time (HH:MM:SS): ")
    setalarm(alarmtime)