"""
Executes the sync-sequence at the beginning of a new trial

"""
#$Id: VR_sync_pulse.py 2223 2014-02-19 17:02:58Z s1054175 $
#$Source$


import time
from VR_vars import VrVars as vrv

# this function decodes the current number of the trial into binary and sends it to the arduino
def send_sync():
    vrv.mc.write(bytes('0', 'UTF-8'))
    time.sleep(0.02)
    vrv.mc.write(bytes('1', 'UTF-8'))
    time.sleep(0.02)
    vrv.mc.write(bytes('0', 'UTF-8'))
    time.sleep(0.02)
    vrv.mc.write(bytes('1', 'UTF-8'))
    time.sleep(0.02)
    vrv.mc.write(bytes('0', 'UTF-8'))
    time.sleep(0.02)
    
    vrv.mc.write(bytes('{0:08b}'.format(vrv.tot_trials)[0], 'UTF-8'))
    time.sleep(0.05)
    vrv.mc.write(bytes('{0:08b}'.format(vrv.tot_trials)[1], 'UTF-8'))
    time.sleep(0.05)
    vrv.mc.write(bytes('{0:08b}'.format(vrv.tot_trials)[2], 'UTF-8'))
    time.sleep(0.05)
    vrv.mc.write(bytes('{0:08b}'.format(vrv.tot_trials)[3], 'UTF-8'))
    time.sleep(0.05)
    vrv.mc.write(bytes('{0:08b}'.format(vrv.tot_trials)[4], 'UTF-8'))
    time.sleep(0.05)
    vrv.mc.write(bytes('{0:08b}'.format(vrv.tot_trials)[5], 'UTF-8'))
    time.sleep(0.05)
    vrv.mc.write(bytes('{0:08b}'.format(vrv.tot_trials)[6], 'UTF-8')) 
    time.sleep(0.05)
    vrv.mc.write(bytes('{0:08b}'.format(vrv.tot_trials)[7], 'UTF-8'))
    time.sleep(0.05)
    vrv.mc.write(bytes('{0:08b}'.format(0)[0], 'UTF-8'))    

    vrv.mc.write(bytes('0', 'UTF-8'))    
    time.sleep(0.02)
    vrv.mc.write(bytes('1', 'UTF-8'))    
    time.sleep(0.02)
    vrv.mc.write(bytes('0', 'UTF-8'))    
    time.sleep(0.02)
    vrv.mc.write(bytes('1', 'UTF-8'))   
    time.sleep(0.02)
    vrv.mc.write(bytes('0', 'UTF-8'))    
    time.sleep(0.02)

