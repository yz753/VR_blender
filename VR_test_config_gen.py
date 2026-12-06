'''Generate config csv file for test sessions'''

__version__ = "$Id: VR_configcsv_generator.py 2375 2026-03-19 08:54:03Z s2155699 $"
#$Source$

import numpy as np
import pandas as pd
import random
from VR_training_config_gen import _get_input, write_metadata, check_trial_ratio, trial_type_gen

if __name__ == "__main__":
    metadata = write_metadata()
    trial_number = _get_input('Trial number (typically 1000): ', cast=int)
    trial_type_ratio, max_consecutive_nonbeaconed = check_trial_ratio(trial_number, probe_ratio=0)
    file_name = []
    
    all_trial_type, all_reward_type = trial_type_gen(int(trial_number*3), max_consecutive_nonbeaconed, trial_type_ratio, probe_ratio=0)
    
    # unrewarded session in the middle
    all_reward_type[trial_number:(2*trial_number)] = [0] * trial_number
    # this is different to probe trials in training sessions because it still differentiates beaconed & nonbeaconed
    
    row = []
    for i, trial_type in enumerate(all_trial_type):
        row.append(
            'track;' + str(trial_type) +
            ';rew_delay;0.0;gain modulation;1.0;rewarded;' +
            str(all_reward_type[i]) +
            ';Reset;20;RZ start;8.8;RZ end;11.0;frequency;1;'
            'pulse_duration;100;max_duration;5;location_on;3.0;'
            'location_off;9.0;Valve_Open_Time;0.07'
        )
    df = pd.DataFrame(row)
    
    dfs = [
        df.iloc[:trial_number],
        df.iloc[trial_number:(2 * trial_number)],
        df.iloc[(2 * trial_number):]
    ]
    names = [
        "trial_schemas_ratio_" + str(trial_type_ratio[0]) + str(trial_type_ratio[1]) + "_test_rewarded1_day_" + str(metadata["Day"]) + ".csv",
        "trial_schemas_ratio_" + str(trial_type_ratio[0]) + str(trial_type_ratio[1]) + "_test_unrewarded_day_" + str(metadata["Day"]) + ".csv",
        "trial_schemas_ratio_" + str(trial_type_ratio[0]) + str(trial_type_ratio[1]) + "_test_rewarded2_day_" + str(metadata["Day"]) + ".csv"
    ]
    
    assert all(len(d) == trial_number for d in dfs), "Dataframe split error"
    
    meta_row = pd.DataFrame([[
        str(metadata["Training or test"]) +
        ";Length(min);" + str(metadata["Length(min)"]) +
        ";Day;" + str(metadata["Day"]) +
        ";ExpGroup;" + str(metadata["ExpGroup"]) +
        ";Mouse;M" + str(metadata["Mouse"]) +
        ";DOB;" + str(metadata["DOB"]) +
        ";Strain;" + str(metadata["Strain"]) +
        ";Stop Threshold;3;Valve Open Time;0.1;Comments;" +
        str(metadata["Comments"])
    ]])
    
    for d, name in zip(dfs, names):
        d_out = pd.concat([meta_row, d], ignore_index=True)
        d_out.to_csv(name, index=False, header=False)
        file_name.append(name + ';')
        
    # save session_config file
    final_file_name = ''.join(file_name)
    df2 = pd.DataFrame([final_file_name])
    df2.to_csv('test_session_config.csv', index=False, header=False)