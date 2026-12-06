#$Id: logger.py 2219 2014-02-19 16:35:30Z s1054175 $
"""
Duplicate any output written to the terminal in a logfile so we have
a peristent copy of what information was provided during the experiment

"""

import sys

class Logger:
    def __init__( self, filename="Default.log" ):
        self.terminal = sys.stdout
        self.log = open( filename, "a" )
        
    def write( self, message ):
        self.terminal.write( message )
        self.log.write( message )
        
    def close( self ):
        self.log.close()
        sys.stdout = self.terminal
        
    def flush(self):
        pass
        