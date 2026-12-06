"""
script to close files and shutdown the game engine

"""
__version__ = "$Id: VR_shutdown.py 2242 2014-02-25 13:46:55Z s1054175 $"
#$Source$

# execute main block
if __name__ == "__main__":
    import sys
    import os
    sys.path.append(os.getenv("HOME") + "/py3env/lib/python3.4/site-packages/") 
    sys.path.append(os.getenv("HOME") + "/Documents/YIMING/blender_v1/")
    
    from bge import *
    import GameLogic as GL
    from VR_vars import VrVars as vrv
    import time
    import traceback    # to trace exception
    
    # disable tracking before shutting down session
    vrv.track_exec = False    
    
    time_elapsed = round(time.time(), 2) - round(vrv.t0, 2)    # determine the amount of time elapsed since the start of the session
    
    sens = GL.getCurrentController().sensors['quitBGE']   # required to read state of calling sensor
    
    # only if the button is pressed down should the next block execute, otherwise ignore the call. This is roundabout, but there is no other way to avoid this script being called twice
    if sens.positive:   
    
        print('-------------------------------')
        print('USER ABORT')
    
        print('-')
        print('Total Number of trials: ' + str(vrv.tot_trials) + ', Successful trials: ' + str(vrv.rew_success))   
        print('Beaconed success: ' + str(vrv.beaconed_success))
        print('Non-beaconed success: ' + str(vrv.nonbeaconed_success))
        print('Probe success: ' + str(vrv.probe_success))
        print('Total time elapsed (sec): ', round(time_elapsed, 2))
        print('-')        
        
        try:
    
            vrv.datafile.close()
            print('Datafile closed.')
            try:
                vrv.mc.close()
                print('Serial connection to microcontroller closed...')
            except:
                print('Unable to close microcontroller connection.')
    
        except:
            print('WARNING: ')
            traceback.print_exc(file=sys.stdout)
        finally:
            print('Quitting game engine...')
            sys.stdout.close()        
            logic.endGame()
