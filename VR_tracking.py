"""
Tracks movement of treadmill, updates the VR Accordingly. Further it 
controls reward delivery and writes data into a table for postprocessing in 
the shutdown script.

"""
__version__ = "$Id: VR_tracking.py 2375 2014-05-19 08:54:03Z s1054175 $"
#$Source$


# execute main block
if __name__ == "__main__":
    # Blender comes with a bundled python 3. To install extra modules I install them with the
    # local python 3 interpreter and make the blender bundled python look in the local python packages folder. It's ugly, I know.
    import sys
    import os
    sys.path.append(os.getenv("HOME") + "/py3env/lib/python3.4/site-packages/") 
    sys.path.append(os.getenv("HOME") + "/Documents/YIMING/blender_v1/")
    
    from bge import *
    import time 
    import threading 
    import serial
    import traceback
    
    from VR_vars import VrVars as vrv
    from VR_sync_pulse import send_sync

    from rigsettings import TREADMILL_GAIN, TREADMILL_DIRECTION #this needs changing to reflect each task

    # valve is operated in a separate function that runs in its own thread so we don't block execution while we wait for the duration that valve is open   
    def openValve():   
        vrv.mc.write(bytes('r', 'UTF-8'))
        time.sleep(vrv.valve_open)
        vrv.mc.write(bytes('t', 'UTF-8'))
    
    # only execute the rest if tracking is enabled
    if vrv.track_exec == True:

        
        # this is just a flag that tells us if the location has been reset in this cycle. Important for some calculations
        did_reset = False   
        
        # below to variable are set to 1 if the mouse either received a reward or passed through the RZ without getting one
        reward_received = 0
        reward_failed = 0
        
        
        # get current camera position
        cont = logic.getCurrentController() 
        obj = cont.owner 
        camera_pos = obj.localPosition[0]	   
        
        # reset camera location if it reaches the end of the track
        if camera_pos > vrv.reset:    
#            vrv.tot_trials += 1 this shouldn't be here
            threading.Thread(target = send_sync).start()    # send sync signal to ephys PC
            
            # read information for the current trial
            cur_trial = vrv.trials[ vrv.tot_trials % vrv.trials_listlen -1 ]
            vrv.track = float(cur_trial[1])
            vrv.delay = float(cur_trial[3])
            vrv.gain_mod = float(cur_trial[5])
            vrv.rewarded = float(cur_trial[7])
            vrv.reset = float(cur_trial[9])
            vrv.rz_start = float(cur_trial[11])
            vrv.rz_stop = float(cur_trial[13])
            
			# reset camera to start of track
            obj.localPosition = [0.0, vrv.track, 0.25]  
            camera_pos = obj.localPosition[0]	    
            
            # reset variables for next trial
            did_reset = True
            vrv.reward_visited = 0
            vrv.in_RZ = 0
            vrv.sound_played = 0
            subtract_tracklength = 1
            vrv.trial_lick = 0
        else:
            subtract_tracklength = 0
        
        # Store location and time of up to 12 samples to calculate running speed       
        vrv.speed_run_avg[ vrv.speed_run_avg_i ][ 0 ] = camera_pos - (vrv.lastpos - (vrv.reset*subtract_tracklength))   # store the distance difference
        vrv.speed_run_avg[ vrv.speed_run_avg_i ][ 1 ] = round(time.time() - vrv.t0,6) - vrv.lasttime # store the time difference
        vrv.speed_run_avg_i += 1 # essentially I'm storing the difference values in a circular fashion
        
        if vrv.speed_run_avg_i > 5:
            vrv.speed_run_avg_i = 0
            
        tot_ddist = 0.0
        tot_dtime = 0.0
        for i in range(6):
            tot_ddist += vrv.speed_run_avg[ i ][ 0 ]
            tot_dtime += vrv.speed_run_avg[ i ][ 1 ]
        
        running_speed = ((tot_ddist * 10) / tot_dtime) / vrv.gain_mod   # *10 so we go from virtual units to centimetres. Adjust for the gain.
          
        # check if animal is moving (i.e. speed over a certain threshold (i.e. speed has dropped below a certain threshold)
        if running_speed > vrv.stop_thresh: # this block checks whether the animal has stopped for a certain amount of time
            vrv.stop_timer = time.time()
            vrv.stopped = False  
            vrv.track_has_stopped = False
        
        # check if animal has stopped for the reward delay time
        # +0.001 is a safety measure as otherwise there is a potential that the time that has passed since the execution of the previous block
        # can trigger vrv.stopped to be set to true
        if (time.time() - vrv.stop_timer) > (vrv.delay+0.001):
            vrv.stopped = True
        
		# flag to indicate when tone was played
        tone = 0
        if running_speed <= vrv.stop_thresh and camera_pos > vrv.rz_start and camera_pos < vrv.rz_stop and vrv.sound_played == 0 and vrv.reward_visited == 0 and vrv.rewarded == 1: # if mouse stops in reward zone, play sound regardless of delay
                vrv.aud_dev.play(vrv.factory)
                vrv.sound_played = 1
                tone = 1
        
                
        if camera_pos > vrv.rz_start and camera_pos < vrv.rz_stop:
            vrv.in_RZ = 1
        
            if vrv.stopped == True and vrv.reward_visited == 0:                    
                vrv.tot_trials += 1
                if vrv.rewarded == 1:
                    threading.Thread(target = openValve).start()    # dispense reward
                    if vrv.track == 0:
                        vrv.beaconed_success += 1
                        vrv.beaconed_total_trials += 1
                    else:
                        vrv.nonbeaconed_success += 1
                        vrv.nonbeaconed_total_trials += 1
                        
                    reward_received = 1
                    print(str(round(time.time() - vrv.t0, 2)), ': Successful trial. Licks: ', str(vrv.trial_lick))
 #                   if (vrv.tot_trials%5 == 0):
                        
                elif vrv.rewarded == 0:
                    reward_received = 2 # on probe trials: indicate it was successful and make it clear in the raw data that a reward would have been dispensed
                    vrv.probe_success += 1
                    vrv.probe_total_trials += 1
                 
                    print(str(round(time.time() - vrv.t0, 2)), ': Successful _probe_ trial. Licks: ', str(vrv.trial_lick))
                vrv.rew_success += 1
                vrv.reward_visited = 1
                reward_received = 1
                reward_failed = 0
                trial_success = 1
                
                #print('vrv.sound_played: ', str(vrv.sound_played), ' runnning speed: ', str(running_speed))
                
        elif camera_pos > vrv.rz_stop and vrv.in_RZ == 1 and vrv.reward_visited == 0: # if it has run past the reward zone, indicate that it failed the trial
            vrv.tot_trials += 1
            vrv.reward_visited = 1
            vrv.in_RZ = 0            
            if vrv.rewarded == 1:             
                reward_failed = 1
                print(str(round(time.time() - vrv.t0, 2)), ': Failed trial. Licks: ', str(vrv.trial_lick))
                if vrv.track == 0:
                    vrv.beaconed_failure += 1
                    vrv.beaconed_total_trials += 1
                else:
                    vrv.nonbeaconed_failure += 1
                    vrv.nonbeaconed_total_trials += 1
                
            elif vrv.rewarded == 0:
                reward_failed = 2
                print(str(round(time.time() - vrv.t0, 2)), ': Failed _probe_ trial. Licks: ', str(vrv.trial_lick))
                vrv.probe_failure += 1
        
		
        # READ ROTARY SENSOR 
        distance = 0
        h = 0    
        
        
        
        # the entire buffer, timeout = 0 hence it won't wait until this buffer is full.
        try:
            x = vrv.mc.read(1000)          
        except serial.serialutil.SerialException:
            x = []
            vrv.mc.close()
            print("ERROR: can't read rotary encoder.")
            traceback.print_exc(file=sys.stdout)
        except ValueError:
            x = []
            print("WARNING: couldn't read from rotary encoder. Ignore if session has finished.")
            
        # convert bytearray to list of individual byte objects    
        L = [x[k:k+1] for k in range(len(x))] 
        
        # switched to 1 if a lick was detected 
        lick_detected = 0        
        
        # add up the number of positive and negative pulses
        for k in L: 
            r_byte = int.from_bytes(k, byteorder = 'big')   
			# if the value of the package was >1 it means a lick-signal was sent
            if r_byte > 1:
                #print('LICK')
                lick_detected = 1
                vrv.trial_lick += 1
                h -= 1  # don't count a byte the was sent by the licksensor
            else:
                distance += r_byte
            h += 1  
        
        # move camera forward 
        obj.position.x += ((distance - (h - distance)) / TREADMILL_GAIN * TREADMILL_DIRECTION) * vrv.gain_mod 
        
        # store current location and time for next cycle
        vrv.lastpos = camera_pos 
        vrv.lasttime = round(time.time() - vrv.t0,6)   
        
        # write datafile        
        try:            
            vrv.datawriter.writerow([(time.time() - vrv.t0), obj.localPosition[0], running_speed,
                                     running_speed/vrv.gain_mod, vrv.track, vrv.rewarded,
                                     reward_received, reward_failed, lick_detected, tone, round(obj.localPosition[1],2),
                                     vrv.beaconed_success,
                                     vrv.beaconed_failure,
                                     vrv.beaconed_total_trials,
                                     vrv.nonbeaconed_success,
                                     vrv.nonbeaconed_failure,
                                     vrv.nonbeaconed_total_trials,
                                     vrv.probe_success,
                                     vrv.probe_failure,
                                     vrv.probe_total_trials,
                                     vrv.tot_trials, vrv.gain_mod,
                                     vrv.rz_start, vrv.rz_stop])  #write logfile entry

        except Exception as e:
            print("WARNING: failed to write to datafile. Data lost. Ignore if session has finished.\n" + e)
        
