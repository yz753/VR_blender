"""
Finishes the sessions and quits BGE after the pre-defined period of time

"""

__version__ = "$Id: VR_meta.py 2242 2014-02-25 13:46:55Z s1054175 $"
#$Source$

# execute main block
if __name__ == "__main__":
    
    import sys
    import os
    sys.path.append(os.getenv("HOME") + "/py3env/lib/python3.4/site-packages/") 
    sys.path.append(os.getenv("HOME") + "/Documents/YIMING/blender_v1/")
    
    from bge import logic
    import bge
    import time, traceback
    import sys
    
    from VR_vars import VrVars as vrv
        
    time_elapsed = round(time.time(), 2) - vrv.t0    # determine the amount of time elapsed since the start of the session
    
    #elif time_elapsed >= 5400.0:
    if time_elapsed >= (vrv.explen*60) and vrv.meta_exec == False:

        # disable tracking before shutting down session
        vrv.track_exec = False        
        
        # set meta-semaphore so it isn't executed multiple times
        vrv.meta_exec = True
        
        try:
    
            print('-------------------------------')
            print("!!!!!!!!!!! This is VR_meta from core folder running")
            print('SESSION COMPLETE')
            print('-')
            print('Total Number of trials: ' + str(vrv.tot_trials) + ', Successful trials: ' + str(vrv.rew_success))   
            print('Beaconed success: ' + str(vrv.beaconed_success))
            print('Non-beaconed success: ' + str(vrv.nonbeaconed_success))
            print('Probe success: ' + str(vrv.probe_success))
            print('Total time elapsed (sec): ', round(time_elapsed, 2))
            print('-')  
    
            vrv.datafile.close()
            print('Datafile closed.')
            try:
                vrv.mc.close()
                print('Serial connection to speed-mbed closed...')
            except:
                print('Unable to close mbed connection.')    
    
        except:
            print('WARNING: ')
            traceback.print_exc(file=sys.stdout)
        finally:
            print('Quitting game engine...')
            sys.stdout.close() 
            logic.endGame()
    
