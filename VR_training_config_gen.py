'''Generate config csv file for training sessions'''

__version__ = "$Id: VR_configcsv_generator.py 2375 2026-03-19 08:54:03Z s2155699 $"
#$Source$

import numpy as np
import pandas as pd
import random

def trial_type_gen(trial_num, capped_nonbeacon, trial_type_ratio, probe_ratio):
    reward_list = random.choices([0,1], k=trial_num, weights=[probe_ratio, 1-probe_ratio])
    
    # beaconed is 0, non-beconed is 10, probe is 20
    trial_list_len = int(sum(reward_list)) # exclude probe trials from the beaconed-non-beaconed trial type allocation
    ratio_sum = trial_type_ratio[0] + trial_type_ratio[1]
    r_beaconed = trial_type_ratio[0]/ratio_sum
    n_beaconed = round(trial_list_len * r_beaconed)
    n_nonbeaconed = trial_list_len - n_beaconed
    
    if n_nonbeaconed > capped_nonbeacon * (n_beaconed + 1):
        raise ValueError(
            "Impossible ratio: need " + str(n_nonbeaconed) +
            " non-beaconed trials, but cap=" + str(capped_nonbeacon) +
            " with " + str(n_beaconed) +
            " beaconed trials allows at most " +
            str(capped_nonbeacon * (n_beaconed + 1)) + "."
        )
    gaps = [0] * (n_beaconed + 1)
    remaining = n_nonbeaconed

    while remaining > 0:
        choices = [i for i in range(len(gaps)) if gaps[i] < capped_nonbeacon]
        i = random.choice(choices)
        gaps[i] += 1
        remaining -= 1

    trial_list = []
    for i in range(n_beaconed):
        trial_list.extend([10] * gaps[i])
        trial_list.append(0)
    trial_list.extend([10] * gaps[-1])
    trial_iter = iter(trial_list)
    final_trial_list = [20 if r == 0 else next(trial_iter) for r in reward_list]
    
    return final_trial_list, reward_list


def _get_input(prompt, cast = str, condition = lambda x: True, err = "Invalid input. Please try again."):
    while True:
        try:
            value = cast(input(prompt))
            if not condition(value):
                raise ValueError
            return value
        except:
            print(err)
            

def write_metadata():
    return {
        'Training or test': _get_input('Training or test (training/test): ', condition=lambda x: x in ['training', 'test']),
        'Length(min)': _get_input('Length of the session (min) (training is 30, test is 10): ', cast=int),
        'Day': _get_input('Day: ', cast=int),
        'ExpGroup': _get_input('Experiment Group: ', cast=int),
        'Mouse': _get_input('Mouse (WITHOUT M): '),
        'DOB': _get_input('Date of Birth (YYYYMMDD): ', cast=int),
        'Strain': _get_input('Strain: '),
        'Comments': _get_input('Comments: ')
    }


def get_trial_ratio_input(prompt = "beaconed_nonbeaconed_ratio (e.g., 1,5): "):
    while True:
        s = input(prompt).strip()
        two_num = [x.strip() for x in s.split(",")]  
        if len(two_num) != 2 or not all(x.isdigit() for x in two_num):  
            print("Invalid input. Please enter exactly two positive integers separated by a comma, e.g. 1,5.")
            continue
        for x in two_num:
            if int(x) <= 0:
                raise ValueError("Both numbers must be positive integers.")
        return tuple(map(int, two_num))


def feasbility_check(trial_num, capped_nonbeacon, trial_type_ratio, probe_ratio):
    reward_list = random.choices([0,1], k=trial_num, weights=[probe_ratio, 1-probe_ratio])
    
    # beaconed is 0, non-beconed is 10, probe is 20
    trial_list_len = int(sum(reward_list)) # exclude probe trials from the beaconed-non-beaconed trial type allocation
    ratio_sum = trial_type_ratio[0] + trial_type_ratio[1]
    r_beaconed = trial_type_ratio[0]/ratio_sum
    n_beaconed = round(trial_list_len * r_beaconed)
    n_nonbeaconed = trial_list_len - n_beaconed
    
    return n_nonbeaconed <= capped_nonbeacon * (n_beaconed + 1), n_nonbeaconed, n_beaconed


def check_trial_ratio(trial_num, probe_ratio):
    while True:
        ratio = get_trial_ratio_input()
        capped_nonbeacon = _get_input('Max consecutive non-beaconed trials: ', cast=int)
        is_feasible, n_nonbeaconed, n_beaconed = feasbility_check(trial_num, capped_nonbeacon, ratio, probe_ratio)
        if is_feasible:
            return ratio, capped_nonbeacon
        print(
            "Impossible ratio: need " + str(n_nonbeaconed) +
            " non-beaconed trials, but cap=" + str(capped_nonbeacon) +
            " with " + str(n_beaconed) +
            " beaconed trials allows at most " +
            str(capped_nonbeacon * (n_beaconed + 1)) + "."
        )


if __name__ == "__main__":
    metadata = write_metadata()
    
    probe_ratio = _get_input('Probe ratio (e.g., 0.2): ', condition=lambda x: 0<= x <= 1, cast=float)
    trial_number = _get_input('Trial number (typically 1000): ', cast=int)

    trial_type_ratio, max_consecutive_nonbeaconed = check_trial_ratio(trial_number, probe_ratio)
    all_trial_type, all_reward_type = trial_type_gen(trial_number, max_consecutive_nonbeaconed, trial_type_ratio, probe_ratio)

    row = [
        str(metadata["Training or test"]) +
        ";Length(min);" + str(metadata["Length(min)"]) +
        ";Day;" + str(metadata["Day"]) +
        ";ExpGroup;" + str(metadata["ExpGroup"]) +
        ";Mouse;M" + str(metadata["Mouse"]) +
        ";DOB;" + str(metadata["DOB"]) +
        ";Strain;" + str(metadata["Strain"]) +
        ";Stop Threshold;3;Valve Open Time;0.1;Comments;" +
        str(metadata["Comments"])
    ]
    for i, trial_type in enumerate(all_trial_type):
        row.append(
            "track;" + str(trial_type) +
            ";rew_delay;0.0;gain modulation;1.0;rewarded;" +
            str(all_reward_type[i]) +
            ";Reset;20;RZ start;8.8;RZ end;11.0;frequency;1;"
            "pulse_duration;100;max_duration;5;location_on;3.0;"
            "location_off;9.0;Valve_Open_Time;0.07"
        )
    df = pd.DataFrame(row)
    
    schemas_file_name = (
        "trial_schemas_ratio_" +
        str(trial_type_ratio[0]) +
        str(trial_type_ratio[1]) +
        "_probe_ratio_" +
        str(probe_ratio) +
        "_training_day_" +
        str(metadata["Day"]) +
        ".csv"
    )
    df.to_csv(schemas_file_name, index=False, header=False)
    # save session_config file
    df2 = pd.DataFrame([schemas_file_name + ";"])
    df2.to_csv('training_session_config.csv', index=False, header=False)
    