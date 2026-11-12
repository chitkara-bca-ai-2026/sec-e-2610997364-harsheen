hh=mm=sec=0
while hh<12:
    while mm<60:
        while sec<60:
            print(hh,":",mm,":",sec)
            sec+=1
        sec=0
        mm+=1
    mm=0
    hh+=1

#using time sleep to print the time in real time
import time
hh=mm=sec=0
while hh<12:
    while mm<60:
        while sec<60:
            print(hh,":",mm,":",sec)
            sec+=1
            time.sleep(1)  # Sleep for 1 second
        sec=0
        mm+=1
    mm=0
    hh+=1