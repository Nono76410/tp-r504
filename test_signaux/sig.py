#!/usr/bin/python3
import os
import signal as sig
from time import sleep
import sys

def signal_handler(s, frame):
    print( "réception du signal ", sig.Signals(s).name )
    if sig.Signals(s) == sig.SIGINT:
        print("SIGSTOP reçu, fin du programme")
        sys.exit(0)    
    if sig.Signals(s) == sig.SIGQUIT:
            print("SIGSTOP reçu, fin du programme")
            
    
sig.signal(sig.SIGINT, signal_handler)
sig.signal(sig.SIGQUIT, signal_handler)

x=1
while True:
    print("pid=", os.getpid(), x)
    sleep(.5)
    x += 1
    