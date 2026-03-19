'''
Written for Oxford Perception Lab. 

This is a template for running a behavioural experiment in PsychoPy, while also sending triggers to an AOSLO system.

I have included some example code for how to encode trial and block numbers into the photodiode signal, and how to signal stimulus changes. You can edit this as needed for your experiment.

Good luck, and let me know if you have any questions!

'''

from SetupExperiment import *


class Task():
    def __init__(self, win):
        super(Task, self).__init__()
        
        self.win = win
        self.win2 = win2
        # You can make your global variable into class variables here, assimung you may want to update them somehow.
        self.trials = HowManyTrials

        # For phorodiode triggering of AOSLO image aquisition
        # DO NOT CHANGE THE COLOURS FOR ENCODING! 
        # These signals have been optimised for detection in the AOSLO data, so changing the colours WILL make it difficult to decode the signals later on.
        self.trigger = visual.Rect(self.win2, size=(trigger_size, trigger_size) , lineWidth=5, fillColor=True , color= '#ffffff', lineColor=False, pos=(trigger_x, trigger_y), autoDraw=False, opacity=1)
        self.one = '#a0a0a0'
        self.zero = '#202020'
        self.StimulusChange = '#606060'
        self.onset = '#ffffff'
        self.delay_data = None
    
        # class variables for saving data
        self.AllResults = []

        # Okat, run your study here!
        self.RunCondition()


        
    def stimulus_change(self):

        self.trigger.fillColor = self.StimulusChange
        self.trigger.draw()
        self.win2.flip()
        self.lineX.draw()
        self.lineY.draw()
        self.right_rect.draw()
        self.win.flip()
        core.wait(0.03)
        self.trigger.fillColor = '#000000'
        self.trigger.draw()
        self.win2.flip()

        return 0 
    

    def update_trigger(self, num):
        if num == '1':
            self.trigger.fillColor = self.one 
        else:
            self.trigger.fillColor= self.zero
        return 0
        
        
    def binary_encoder(self, whole_binary_seq):
        
        self.trigger.fillColor = '#000000'
        self.trigger.draw()
        self.win2.flip()
        # edit timing as needed
        core.wait(0.04)
         
        # how long should each bit be?
        for d in range(len(whole_binary_seq)):
            digit = whole_binary_seq[d]
            
            # display bit
            self.update_trigger(digit)
            self.trigger.draw()
            self.win2.flip()
            core.wait(0.04)
            
            # dark between bits
            self.trigger.fillColor = '#000000'
            self.trigger.draw()
            self.win2.flip()
            core.wait(0.02)
            
        self.trigger.fillColor = '#000000'
        self.win2.flip()
        core.wait(0.02)
        
        return 0 
        

    def RunCondition(self):
        
        
        for j in range(StartBlock, HowManyBlocks, 1):
            for i in range(StartTrial, self.trials, 1):

                # Turn your trial and block number into binary, and then into an array of digits. 
                # You can encode this into the photodiode signal to sync with the AOSLO data.
                # If you want to encode faster, use less bits here. 
                # You can also test the timings used in encoding and see if they appear in the signal to adjust the timing. 

                binary_block_number = '{0:06b}'.format(j)
                binary_trial_number = '{0:06b}'.format(i)
         
                whole_binary_seq = str(binary_block_number) + str(binary_trial_number)
                array_seq = [x for x in whole_binary_seq]


                # Trigger imaging 
                self.trigger.fillColor = '#ffffff'
                self.trigger.draw()
                self.win2.flip()
                # Encode after triggering, but whenever you have enough time to do it 
                self.binary_encoder(array_seq)

                # Measure the delay between the trigger onset and the actual start of the imaging, and use this delay here
                core.wait(self.delay_data)
                self.trigger.fillColor = '#000000'
                self.trigger.draw()
                self.win2.flip()
                
                # Stimulus change signals cn be decoded to look for significant events in the AOSLO data
                self.stimulus_change()

                CurrentResults = ['Whatever behavioural data you want to save for this trial goes here', 'You can have as many columns as you want!'] 
                # Save your results after each trial 
                self.AllResults.append(CurrentResults)
                
                
            if j < HowManyBlocks-1:
                self.SaveResults()
                self.SetTextOnScreen(f'Ccompleted block {j+1} of {HowManyBlocks}!\n Feel free to take a break! \n\nPress [return] to continue...')

        self.SaveResults()
        
        self.SetTextOnScreen(f'You have completed the experiment!\n Thank you for your participation! \n\nPress [return] to exit...')

        return 0 
    
        

    def SetTextOnScreen(self, text):
        ''' 
        Helper function to set text on the screen. You can use this to display instructions, or feedback between blocks etc.
        You need to remember to rotate the text box for the projector screen.
        '''

        TextBox = visual.TextBox2(self.win2, text, pos=(0,0), alignment='center', ori=0)
        TextBox2 = visual.TextBox2(self.win, text, pos=(0,0), alignment='center', ori=-90)

        TextBox2.draw()
        TextBox.draw()
        
        self.win.flip()
        self.win2.flip()

        # Wait until 'enter' is pressed to continue
        while True:
            key = event.getKeys()
            if len(key) != 0:
                if key[0] == 'return':
                    return 0
            else:
                continue
    
        
    def SaveResults(self, fname=None):
        """
        Used to save results to a csv file. 
        If the file already exists, we just append to it. Otherwise,
        we need to create a new file.
        """

        filename = 'OXF' + str(RandomIdentifier) + '.csv'            
        titles =  ['', ''] # add your column titles here, these will be the headers in your csv file.

        filename = os.path.join(SaveData, filename)
        DF = pd.DataFrame(self.AllResults, columns=titles)
        DF.to_csv(filename, index=False)
        
        return 0 
    
    
# Run the experiment!
Task(win)