from m5stack import *
from m5ui import *
from uiflow import *

class Screen:
  
  def __init__(self, l = []):
    self.listElt = l
    self.hide()
  
  def show(self):
    for e in self.listElt:
      e.show()
  
  def hide(self):
    for e in self.listElt:
      e.hide()

