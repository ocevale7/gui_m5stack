from m5stack import *
from m5ui import *
from uiflow import *
import wifiCfg

class Wifi:
  
  def __init__(self, posXWifi = 38, posYWifi = 7):
    self.posXWifi = posXWifi
    self.posYWifi = posYWifi
    
    self.crossWifi = M5TextBox(posXWifi, posYWifi - 7, "X", lcd.FONT_DejaVu40, 0xFF0000, rotate=0)
    
    self.listElt = [
      M5Circle(posXWifi + 12, posYWifi + 14, 2, 0x000000, 0x000000),
      M5Rect(posXWifi + 7, posYWifi + 6, 10, 4, 0x000000, 0x000000),
      M5Circle(posXWifi + 7, posYWifi + 8, 2, 0x000000, 0x000000),
      M5Circle(posXWifi + 16, posYWifi + 8, 2, 0x000000, 0x000000),
      M5Rect(posXWifi + 2, posYWifi, 20, 4, 0x000000, 0x000000),
      M5Circle(posXWifi + 2, posYWifi + 2, 2, 0x000000, 0x000000),
      M5Circle(posXWifi + 22, posYWifi + 2, 2, 0x000000, 0x000000),
      M5Circle(posXWifi + 1, posYWifi + 4, 2, 0x000000, 0x000000),
      M5Circle(posXWifi + 23, posYWifi + 4, 2, 0x000000, 0x000000)
      ]
    
    self.hide()
    
  def show(self):
    for e in self.listElt:
      e.show()
    if not(wifiCfg.wlan_sta.isconnected()):
      self.showCrossWifi()
  
  def hide(self):
    for e in self.listElt:
      e.hide()
    self.hideCrossWifi()

  def showCrossWifi(self):
    self.crossWifi.setPosition(self.posXWifi)
    self.crossWifi.show()
  
  def hideCrossWifi(self):
    self.crossWifi.setPosition(self.posXWifi + 25)
    self.crossWifi.hide()
  
  def updateWifiSymbol(self):
    if wifiCfg.wlan_sta.isconnected():
      self.hideCrossWifi()
      self.show()
    else:
      self.showCrossWifi()


