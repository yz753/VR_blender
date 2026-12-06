#$Id: T12_vr1.py 2240 2014-02-24 15:29:48Z s1054175 $

"""
Contain parameters and setting unique to the virtual reality 3 rig.

"""

import os

# Paths to data and session files
EXPFOLDER  = os.getenv("HOME") + "/Documents/YIMING/blender_v1/"
DATAFOLDER = os.getenv("HOME") + "/Documents/YIMING/blender_v1/output/"

# Path to soundfile
SOUNDFILE = os.getenv("HOME") + "/Documents/YIMING/blender_v1/reward.ogg"

# Serial connection for microntroller
MC = "/dev/ttyACM0"
MC1 = "/dev/ttyACM1"
MC2 = "/dev/ttyACM2"
MC3 = "/dev/ttyACM3"
MC4 = "/dev/ttyACM4"
S4 = "/dev/ttyS4"

PREFIX = 'YZ_'

# Default treadmill gain
TREADMILL_GAIN = 265.258
TREADMILL_GAIN = 795.775

# Allows user to switch treadmill direction
TREADMILL_DIRECTION = 1 

