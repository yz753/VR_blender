# VR_blender task design
Below only applies to test sessions. Training sessions remain exactly the same as the original design.

The central idea is to see changes in MEC spatial code when sensory signal is the same but the reward expectation changes. As the sound signal is a salient sensory signal accompanied with reward delivery, it should remain consistent between rewarded and unrewarded trials.

If the sound is always on, the animal may stay alert all the time, so they may not demonstrate the 'zoning out' period, which is not what we expected.

The animal should have already learnt the task at this time, so keeping the sound off all the time shouldn't affect learning, but as this is different to training trials, this may affect their performance somehow. So the MEC activity change that we might see might reflect generalisation failure/cue structure violation (if they assign CS value to the sound).

One possibility is to do both sequentally within a day (30min ON -> 30min open arena -> 30min OFF) and switch the sequence between individuals. But the previous session can have a leftover effect on the 2nd one, such that the reward expectation has already been changed at the very beginning of the 2nd session.

Perhaps a better way is to have multiple test days, and do one type of test per day but alternating ON and OFF between days. e.g., mouse 1: day1: 30min ON -> 30min open arena, day2: 30min OFF -> 30min open arena, ...; mouse 2: day1: 30min OFF -> 30min open arena, day2: 30min ON -> 30min open arena, ...

One thought on training session design: probe trials should be excluded, because they are identical to unrewarded trials on test days, and they may introduce a memory that 'reward will reappear after some probe trials' and this can affect our results.

## TODO: Fix total_trial issue in the csv generated for test days