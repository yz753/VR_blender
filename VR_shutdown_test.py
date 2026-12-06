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
        print('-----------BLOCK BREAKDOWN-----------')
        print('Rewarded 1\nBeaconed success: ', vrv.rewarded1_beaconed_success, 'Non-beaconed success: ', vrv.rewarded1_nonbeaconed_success, 'Num trials completed: ', (vrv.rewarded1_beaconed_trials + vrv.rewarded1_nonbeaconed_trials), 'Beaconed success rate: ', (vrv.rewarded1_beaconed_success/vrv.rewarded1_beaconed_trials if vrv.rewarded1_beaconed_trials > 0 else "N/A"), 'Non-beaconed success rate: ', (vrv.rewarded1_nonbeaconed_success/vrv.rewarded1_nonbeaconed_trials if vrv.rewarded1_nonbeaconed_trials > 0 else "N/A"))
        print('Unrewarded\nBeaconed success: ', vrv.unrewarded_beaconed_success, 'Non-beaconed success: ', vrv.unrewarded_nonbeaconed_success, 'Num trials completed: ', (vrv.unrewarded_beaconed_trials + vrv.unrewarded_nonbeaconed_trials), 'Beaconed success rate: ', (vrv.unrewarded_beaconed_success/vrv.unrewarded_beaconed_trials if vrv.unrewarded_beaconed_trials > 0 else "N/A"), 'Non-beaconed success rate: ', (vrv.unrewarded_nonbeaconed_success/vrv.unrewarded_nonbeaconed_trials if vrv.unrewarded_nonbeaconed_trials > 0 else "N/A"))
        print('Rewarded 2\nBeaconed success: ', vrv.rewarded2_beaconed_success, 'Non-beaconed success: ', vrv.rewarded2_nonbeaconed_success, 'Num trials completed: ', (vrv.rewarded2_beaconed_trials + vrv.rewarded2_nonbeaconed_trials), 'Beaconed success rate: ', (vrv.rewarded2_beaconed_success/vrv.rewarded2_beaconed_trials if vrv.rewarded2_beaconed_trials > 0 else "N/A"), 'Non-beaconed success rate: ', (vrv.rewarded2_nonbeaconed_success/vrv.rewarded2_nonbeaconed_trials if vrv.rewarded2_nonbeaconed_trials > 0 else "N/A"))
            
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
