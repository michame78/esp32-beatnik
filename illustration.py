# Illustration only. No display electronics are exported to STL or to 3MF.
from beatnik import *
def display():
 result={'LCD-preview':(c(0,0,2.18,17,.22),'#060910',None)}
 for i in [-1,1]:
  eye=(c(0,0,2.12,5.25,.06)^b(0,-2,2.15,12,8,1)).rotate((0,0,i*6)).translate((i*7.7,1,0))
  result['eye'+str(i)]=(eye,'#ffb127',None)
 return result

def exploded(key):
 side=-1 if key.endswith('_L') else 1
 offsets={'02':(0,5,55),'03':(0,0,-31),'04':(0,0,-65),'05':(0,30,0),
          '06':(side*27,12,0),'07':(side*43,12,0),'08':(side*4,-30,-24),
          '09':(side*4,-30,-40),'10':(0,-30,0),'11':(0,0,-46),'12':(0,-30,-19)}
 return offsets.get(key[:2],(0,0,0))
