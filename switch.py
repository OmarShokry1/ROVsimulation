from zope.interface import implementer
from iSwitching import iSwitching

@implementer(iSwitching)
class Relay_Light:
 def __init__(self):
  self.is_active = False
  print("hardware simulation has started light is off")

 def open(self):
  self.is_active = True
  print("light is open")

 def close(self):
  self.is_active = False
  print("light is off")

 def toggle(self):
  self.is_active = not self.is_active

  



   


    