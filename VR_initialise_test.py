"""
This script is execcuted once at the beginning of a session. It reads the
configuration files and stores them for use during the experiment. It further
initialises other variables used during execution as well es establishing
a serial-connection with the microcontroller.

"""
__version__ = "$Id: VR_initialise_test.py 2372 2026-03-26 15:21:27Z s2155699 modified for rewarded-unrewarded-rewarded test trials$"
# $Source$


def load_test_config(vrv, config_name, first_c_vals):
    '''the config file should contain 3 csv file names, each contains all trial info for the 3 parts'''
    vrv.block_trials = []
    vrv.block_trial_len = []
    vrv.block_duration = []
    vrv.block_seq = []
    session_file = csv.reader(
        open(EXPFOLDER + config_name, 'r'),
        delimiter=';', quoting=csv.QUOTE_NONE
        )
    config_path = next(islice(session_file, 0,1))
    for i in range(3):
        config_file = csv.reader(
            open(config_path[i], 'r'),
            delimiter=';', quoting=csv.QUOTE_NONE
        )
        c_vals = next(islice(config_file, 0,1))
        if first_c_vals is None:
            first_c_vals = c_vals
        trials = [row for row in config_file if row != []]
        vrv.block_trials.append(trials)
        vrv.block_trial_len.append(len(trials))
        vrv.block_duration.append(float(c_vals[2]))
        vrv.block_seq.append(config_path[i].split('.')[0].split('_')[-1])
    
    return vrv.block_trials, vrv.block_trial_len, vrv.block_duration, vrv.block_seq, first_c_vals


# execute main block
if __name__ == "__main__":
   
    # blender comes with a bundled python 3. To install extra modules I install them with the
    # local python 3 interpreter and make the blender bundled python look in the local python packages folder. It's ugly but an accepted way of doing it at the time of writing these scripts
    import sys
    import os
    sys.path.append(os.getenv("HOME") + "/py3env/lib/python3.4/site-packages/") 
    sys.path.append(os.getenv("HOME") + "/Documents/YIMING/blender_v1/")
    
    # import required modules
    from bge import *       # import the blender game engine
    import time             # to get current date and time
    import csv              # so we can write to the datafile
    import traceback        # to trace exception
    import serial
    import aud
    from itertools import islice
    
    # Import custom parameters and classes
    from VR_vars import VrVars as vrv
    from logger import Logger
    from rigsettings import DATAFOLDER, EXPFOLDER, MC, SOUNDFILE, PREFIX # MC2 & 3?
    
    # import version numbers from the other VR scripts
    from VR_tracking import __version__ as track_v
    from VR_shutdown import __version__ as sd_v
    from VR_meta import __version__ as m_v
    
    # duplicate console output into logfile
    sys.stdout = Logger(DATAFOLDER + PREFIX + time.strftime('%Y%m%d_%H%M') + '.log')
    print('Datafile created: ' + DATAFOLDER + PREFIX + time.strftime('%Y%m%d_%H%M') + '.log')
    print('')
    
    # Inform user that the startup-script is being executed
    print("Running startup script...")
    print("!!!!!!!!!!! This is VR_initialize for **TEST SESSIONS** from core folder running")
    print('-------------------------------')
    print(__version__)
    print(track_v)
    print(sd_v)
    print(m_v)
    print('')
    print("SESSION STARTED: " + time.strftime('%a, %d.%m.%Y, %H:%M'))
    print('')
    
    # Create datafile, write version numbers
    try:    
        vrv.datafile = open(DATAFOLDER + PREFIX + time.strftime('%Y%m%d_%H%M') + '.csv', 'w', newline = '')
        vrv.datawriter = csv.writer(vrv.datafile, delimiter = ';', quoting = csv.QUOTE_NONE)
        vrv.datawriter.writerow([ __version__ ])  #write logfile entry
        vrv.datawriter.writerow([ track_v ])  #write logfile entry
        vrv.datawriter.writerow([ sd_v ])  #write logfile entry
        vrv.datawriter.writerow([ m_v ])  #write logfile entry
        print('Datafile created: ' + DATAFOLDER + PREFIX + time.strftime('%Y%m%d_%H%M') + '.csv')
        print('')
    except:
        print("ERROR: couldn't create Datafile. Details written to logfile")  
        print(str(traceback.print_exc(file=sys.stdout)))
        logic.endGame()
    
    # Establish connection with microcontroller
    try:
        vrv.mc = serial.Serial(MC, 115200, serial.EIGHTBITS, serial.PARITY_NONE, serial.STOPBITS_ONE, timeout=0) #open file to speed-mbed1
        print('Connection to microcontroller established')
    except:
        print('ERROR: Can\'t find microcontroller.')
        print(str(traceback.print_exc(file=sys.stdout)))
        logic.endGame()
    
    
    # Get path to config file
    # separate training & test config files
    config_file_name = 'test_session_config.csv'
    first_c_vals = None
    print('Loading 3 config files for the 3 blocks of the session...')
    try:
        vrv.block_trials, vrv.block_trial_len, vrv.block_duration, vrv.block_seq, first_c_vals = load_test_config(vrv, config_file_name, first_c_vals)
        print(f'3 config files loaded successfully. Trial numbers: {vrv.block_trial_len}')
    except:
        print(f'ERROR: Can\'t access test session config file')
        print(str(traceback.print_exc(file=sys.stdout)))
        logic.endGame()
    
    # check block schedule, it should be rewarded - unrewarded - rewarded
    assert vrv.block_seq == ['rewarded1', 'unrewarded', 'rewarded2'], f'Block sequence should be rewarded1 - unrewarded - rewarded2 but is {vrv.block_seq}'
    
    # read information from config file into local variables. Advance iterator by 1
    vrv.test = first_c_vals[0]
    vrv.explen = float(first_c_vals[2])
    vrv.day = first_c_vals[4]
    vrv.group = float(first_c_vals[6])
    vrv.mouse = first_c_vals[8]
    vrv.dob = first_c_vals[10]
    vrv.strain = first_c_vals[12]
    vrv.stop_thresh = float(first_c_vals[14])
    vrv.valve_open = float(first_c_vals[16])
    vrv.comments = first_c_vals[18]
    
    # Print information for user
    print('')
    print('SESSION DETAIL:')
    print('-------------------------------')
    print('Mouse: ' + vrv.mouse)
    print('Group: '+ str(vrv.group))
    print('Day: ' + vrv.day)
    print('Strain: '+ vrv.strain)
    print('DOB: '+ vrv.dob)
    print('Block schedule: '+ vrv.block_seq + ' with durations ' + str(vrv.block_duration) + ' and total trial numbers ' + str(vrv.block_trial_len))
    print('Comments: '+ vrv.comments)  #write some information into log
    print('')
    print('-------------------------------')
    
    # start from the 1st block and 1st trial
    vrv.current_block = 0
    # vrv.current_trial = 0
    # also record all trials (block1+block2_block3), now we are at the 1st trial
    vrv.tot_trials = 1
    
    # set up the time that each block should end (offsets from t0). We'll use this to compare against time.time()
    vrv.block_end_time = [
        vrv.block_duration[0],
        vrv.block_duration[0] + vrv.block_duration[1],
        vrv.block_duration[0] + vrv.block_duration[1] + vrv.block_duration[2],
    ] # in min!!!!
    
    # session duration (sum of all 3 blocks)
    vrv.tot_time = sum(vrv.block_duration) # in min!!!!
    
    # THIS IS FOR EACH BLOCK!!!!!
    vrv.trials = vrv.block_trials[0]
    vrv.trials_listlen = len(vrv.trials)
    
    # set up the first trial
    cur_trial = vrv.trials[0]
    vrv.track = float(cur_trial[1])
    vrv.delay = float(cur_trial[3])
    vrv.gain_mod = float(cur_trial[5])
    vrv.rewarded = float(cur_trial[7])
    vrv.reset = float(cur_trial[9])
    vrv.rz_start = float(cur_trial[11])
    vrv.rz_stop = float(cur_trial[13])
    
    # get access to camera and set position for first trial
    cont = logic.getCurrentController() 
    obj = cont.owner
    obj.localPosition = [0.0, vrv.track, 0.25]  
    
    #store the starttime of the experiment
    vrv.t0 = time.time() 
    
    # get access to sound-facilites
    vrv.aud_dev = aud.device()
    vrv.factory = aud.Factory.buffer(aud.Factory(SOUNDFILE))
    
    # set up the buffer for running-speed calculation
    vrv.speed_run_avg = [ [0] * 2 for i in range(6) ] # creates a list of 6 tuples to store the last 6 locations and times to calculate running speed
    vrv.speed_run_avg_i = 0     # index that indicates where to store the next value in the speed array
    vrv.speed_reset_samples = 0 # corrects the running speed when the mouse location is beeing reset
    
    #checks if the mouse had stopped for the defined stop time (relevant for dispensing reward)
    vrv.stopped = False 
    #keeps track when mouse had last stopped
    vrv.stop_timer = 0.0 
    
    # required for speed runnning average
    vrv.lastpos = 0.0   
    vrv.lasttime = 0.0  
    
    # flag raised when mouse has received a reward in a trial
    vrv.reward_visited = 0
    
    # flag raise when mouse is in the RZ
    vrv.in_RZ = 0
    
    # semaphore to make sure the meta script is only executed once at a time
    vrv.meta_exec = False    

    # number of failed trials
    vrv.rew_success = 0  

    # has the current stop no the track already been counted
    vrv.track_has_stopped = False 
    
    # flag if sound has been played in this trial
    vrv.sound_played = 0

    # semaphore for thet racking script. Set to false to stop execution
    vrv.track_exec = True
    
    # count licks per trial
    vrv.trial_lick = 0

    # count performance & behavioural info in different blocks & trial types
    # the number of trials for each block the mouse has completed
    vrv.beaconed_block_total_trials = [0,0,0]
    vrv.nonbeaconed_block_total_trials = [0,0,0]
    vrv.beaconed_block_success = [0,0,0]
    vrv.beaconed_block_failure = [0,0,0]
    vrv.nonbeaconed_block_success = [0,0,0]
    vrv.nonbeaconed_block_failure = [0,0,0]
