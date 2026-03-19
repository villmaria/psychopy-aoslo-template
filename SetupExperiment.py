'''
Set up of experiment. 

This file will be used to set up global variables used in the experiment. 
You do not need to run this code directly, as it will be imported into the main experiment file, but you can run it to check that everything is working.

'''

import numpy as np 
import random
import os 
# import anything you'll need here 
import time
import configparser
from psychopy import visual, core, event, monitors, data, gui, sound
from math import radians, sin, cos, ceil, floor
import pandas as pd 

# Read in config file 
config = configparser.ConfigParser()
DIRNAME = os.path.split(__file__)[0]
path = os.path.join(DIRNAME, "conf.ini")
real_path = os.path.realpath(path)
assert os.path.exists(path), "Configuration file could not be found: {0}".format(path)
config.read(path)

# Get your global variable from the config file here, you can add as many as you like!
DisplayW =  config.getint("Setup", "DisplayW") 
DisplayH =  config.getint("Setup", "DisplayH") 
DisplayPixels = [DisplayW, DisplayH]

# I always like to have a sandbox mode for quick debugging/ running code outside of the system
# and then another option for running on the actual system. You can set this in the conf.ini file.
Monitor = config.get("Setup", "Monitor")
HowManyTrials = config.getint("Setup", "HowManyTrials")
HowManyBlocks = config.getint("Setup", "HowManyBlocks")

# If you want to edit something between particpants like the order of trial types between blocks, 
# you can read in an array like this and iterate throughh it in your experimental loop. 
PracticeBlockOrder = [int(x) for x in config.get("Setup", "PracticeBlockOrder").split(",")]


# For photodiode triggering of AOSLO image aquisition - You should not need to change this unless the photodiode physically moved. 
trigger_size = 150
trigger_x= 620
trigger_y = -400

# Are you saving behavioural data? 
# If you are, you can make a folder to save the data to 
SaveData = os.path.join( os.path.dirname( __file__ ), './' )
SaveData = os.path.join(SaveData, 'behavioural_data')
if os.path.isdir(SaveData) == False:
        os.makedirs(SaveData)

# This is a pop uo for setting the participant identifier at the start of the experiment. 
# You can add as many fields as you like here, and they will be saved in the variable p_data as a list.
myDlg = gui.Dlg(title="Participant Identifier")
myDlg.addField('ID: OXF_', '00')
p_data = myDlg.show() 
RandomIdentifier = p_data[0]
 
    
if Monitor == 'sandbox':
    print('System Sandbox')
    mon_mac15 = monitors.Monitor("Debug", distance=100, width=70)
    win = visual.Window([600, 600], monitor=mon_mac15, units="pix",screen = 1, fullscr=False, color='#404040')
    win2 = visual.Window([600, 600], monitor=mon_mac15, units="pix",screen = 0, fullscr=True, color='#000000')


if Monitor == 'DisplayPlusPlus':
    print('System AOSLO')
    # Projector
    mon_mac15 = monitors.Monitor("AOSLO", distance=100, width=70)
    win = visual.Window([1140, 912], monitor=mon_mac15, units="pix",screen = 2, fullscr=False, color='#404040')
    # D++
    maria_desktop = monitors.Monitor("DisplayPlusPlus", distance=100, width=70)
    win2 = visual.Window(DisplayPixels, monitor=maria_desktop, units="pix",screen = 1, fullscr=True, color='#000000')
