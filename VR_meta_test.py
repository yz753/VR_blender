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
    if time_elapsed >= (vrv.tot_time * 60) and vrv.meta_exec == False:

        # disable tracking before shutting down session
        vrv.track_exec = False        
        
        # set meta-semaphore so it isn't executed multiple times
        vrv.meta_exec = True
        
        try:
            
            vrv.rewarded1_beaconed_trials = vrv.beaconed_block_total_trials[0]
            vrv.rewarded1_nonbeaconed_trials = vrv.nonbeaconed_block_total_trials[0]
            vrv.unrewarded_beaconed_trials = vrv.beaconed_block_total_trials[1]
            vrv.unrewarded_nonbeaconed_trials = vrv.nonbeaconed_block_total_trials[1]
            vrv.rewarded2_beaconed_trials = vrv.beaconed_block_total_trials[2]
            vrv.rewarded2_nonbeaconed_trials = vrv.nonbeaconed_block_total_trials[2]

            # performance per trial type and block
            vrv.rewarded1_beaconed_success = vrv.beaconed_block_success[0]
            vrv.rewarded1_beaconed_failure = vrv.beaconed_block_failure[0]
            vrv.rewarded1_nonbeaconed_success = vrv.nonbeaconed_block_success[0]
            vrv.rewarded1_nonbeaconed_failure = vrv.nonbeaconed_block_failure[0]

            vrv.unrewarded_beaconed_stop = vrv.beaconed_block_success[1] # stopping means reward is expected, similar to the success count for rewarded ones
            vrv.unrewarded_beaconed_pass = vrv.beaconed_block_failure[1] # passing means reward is not expected, similar to the failure count for rewarded ones
            vrv.unrewarded_nonbeaconed_stop = vrv.nonbeaconed_block_success[1]
            vrv.unrewarded_nonbeaconed_pass = vrv.nonbeaconed_block_failure[1]

            vrv.rewarded2_beaconed_success = vrv.beaconed_block_success[2]
            vrv.rewarded2_beaconed_failure = vrv.beaconed_block_failure[2]
            vrv.rewarded2_nonbeaconed_success = vrv.nonbeaconed_block_success[2]
            vrv.rewarded2_nonbeaconed_failure = vrv.nonbeaconed_block_failure[2]
    
            print('-------------------------------')
            print("!!!!!!!!!!! This is VR_meta from core folder running")
            print('SESSION COMPLETE')
            print('-')
            print('-----------BLOCK BREAKDOWN-----------')
            print('Rewarded 1\nBeaconed success: ', vrv.rewarded1_beaconed_success, 'Non-beaconed success: ', vrv.rewarded1_nonbeaconed_success, 'Num trials completed: ', (vrv.rewarded1_beaconed_trials + vrv.rewarded1_nonbeaconed_trials), 'Beaconed success rate: ', (vrv.rewarded1_beaconed_success/vrv.rewarded1_beaconed_trials if vrv.rewarded1_beaconed_trials > 0 else "N/A"), 'Non-beaconed success rate: ', (vrv.rewarded1_nonbeaconed_success/vrv.rewarded1_nonbeaconed_trials if vrv.rewarded1_nonbeaconed_trials > 0 else "N/A"))
            print('Unrewarded\nBeaconed success: ', vrv.unrewarded_beaconed_success, 'Non-beaconed success: ', vrv.unrewarded_nonbeaconed_success, 'Num trials completed: ', (vrv.unrewarded_beaconed_trials + vrv.unrewarded_nonbeaconed_trials), 'Beaconed success rate: ', (vrv.unrewarded_beaconed_success/vrv.unrewarded_beaconed_trials if vrv.unrewarded_beaconed_trials > 0 else "N/A"), 'Non-beaconed success rate: ', (vrv.unrewarded_nonbeaconed_success/vrv.unrewarded_nonbeaconed_trials if vrv.unrewarded_nonbeaconed_trials > 0 else "N/A"))
            print('Rewarded 2\nBeaconed success: ', vrv.rewarded2_beaconed_success, 'Non-beaconed success: ', vrv.rewarded2_nonbeaconed_success, 'Num trials completed: ', (vrv.rewarded2_beaconed_trials + vrv.rewarded2_nonbeaconed_trials), 'Beaconed success rate: ', (vrv.rewarded2_beaconed_success/vrv.rewarded2_beaconed_trials if vrv.rewarded2_beaconed_trials > 0 else "N/A"), 'Non-beaconed success rate: ', (vrv.rewarded2_nonbeaconed_success/vrv.rewarded2_nonbeaconed_trials if vrv.rewarded2_nonbeaconed_trials > 0 else "N/A"))
            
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
    
