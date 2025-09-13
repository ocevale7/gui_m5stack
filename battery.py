from m5stack import *
from m5ui import *
from uiflow import *

class Battery:
  
  def __init__(self, posXBattery = 5, posYBattery = 11):
    self.posXBattery = posXBattery
    self.posYBattery = posYBattery
    
    self.chargingLevel = 0
    
    self.listElt = [
      M5Rect(posXBattery + 1, posYBattery + 1, 6, 8, 0x33cc00, 0x000000),
      M5Rect(posXBattery + 7, posYBattery + 1, 6, 8, 0x33cc00, 0x000000),
      M5Rect(posXBattery + 13, posYBattery + 1, 6, 8, 0x33cc00, 0x000000),
      M5Rect(posXBattery + 19, posYBattery + 1, 6, 8, 0x33cc00, 0x000000),
      M5Rect(posXBattery, posYBattery, 27, 1, 0x000000, 0x000000),
      M5Rect(posXBattery, posYBattery + 1, 1, 8, 0x000000, 0x000000),
      M5Rect(posXBattery, posYBattery + 9, 27, 1, 0x000000, 0x000000),
      M5Rect(posXBattery + 25, posYBattery + 1, 1, 8, 0x000000, 0x000000),
      M5Rect(posXBattery + 26, posYBattery + 3, 2, 4, 0x000000, 0x000000)
      ]
    
    self.hide()
  
  def show(self):
    for e in self.listElt:
      e.show()
  
  def hide(self):
    for e in self.listElt:
      e.hide()

  def updateBatteryLevel(self):
    if(power.isCharging()):
      if self.chargingLevel == 0:
        self.listElt[1].setBgColor(0x000000)
        self.listElt[2].setBgColor(0x000000)
        self.listElt[3].setBgColor(0x000000)
        self.chargingLevel += 1
      elif self.chargingLevel == 1:
        self.listElt[1].setBgColor(0x33cc00)
        self.listElt[2].setBgColor(0x000000)
        self.listElt[3].setBgColor(0x000000)
        self.chargingLevel += 1
      elif self.chargingLevel == 2:
        self.listElt[1].setBgColor(0x33cc00)
        self.listElt[2].setBgColor(0x33cc00)
        self.listElt[3].setBgColor(0x000000)
        self.chargingLevel += 1
      elif self.chargingLevel == 3:
        self.listElt[1].setBgColor(0x33cc00)
        self.listElt[2].setBgColor(0x33cc00)
        self.listElt[3].setBgColor(0x33cc00)
        self.chargingLevel = 0
    else:
      if power.getBatteryLevel() <= 25:
        self.listElt[0].setBgColor(0xff0000)
        self.listElt[1].setBgColor(0x000000)
        self.listElt[2].setBgColor(0x000000)
        self.listElt[3].setBgColor(0x000000)
      elif 25 < power.getBatteryLevel() <= 50:
        self.listElt[0].setBgColor(0x33cc00)
        self.listElt[1].setBgColor(0x33cc00)
        self.listElt[2].setBgColor(0x000000)
        self.listElt[3].setBgColor(0x000000)
      elif 50 < power.getBatteryLevel() <= 75:
        self.listElt[0].setBgColor(0x33cc00)
        self.listElt[1].setBgColor(0x33cc00)
        self.listElt[2].setBgColor(0x33cc00)
        self.listElt[3].setBgColor(0x000000)
      elif 75 <= power.getBatteryLevel() :
        self.listElt[0].setBgColor(0x33cc00)
        self.listElt[1].setBgColor(0x33cc00)
        self.listElt[2].setBgColor(0x33cc00)
        self.listElt[3].setBgColor(0x33cc00)
