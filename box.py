from m5stack import *
from m5ui import *
from uiflow import *

class Box:
  
  def __init__(self, x, y, lenght, width, carac):
    self.posXCase = x
    self.posYCase = y
    self.posTextX = 5
    self.posTextY = 5
    self.carac = carac
    self.caseRect = M5Rect(x, y, lenght, width, 0xFFFFFF, 0x000000)
    self.on = False
    M5TextBox(x + self.posTextX, y + self.posTextY, carac, lcd.FONT_DejaVu24, 0x000000, rotate=0)
  
  def getOn(self):
    self.on = True
    self.caseRect.setBgColor(0xFF0000)
    M5TextBox(self.posXCase + self.posTextX, self.posYCase + self.posTextY, self.carac, lcd.FONT_DejaVu24, 0x000000, rotate=0)
  
  def getOff(self):
    self.on = False
    self.caseRect.setBgColor(0xFFFFFF)
    M5TextBox(self.posXCase + self.posTextX, self.posYCase + self.posTextY, self.carac, lcd.FONT_DejaVu24, 0x000000, rotate=0)
  
  def updateCarac(self, c):
    if self.on:
      self.caseRect.setBgColor(0xFF0000)
    else:
      self.caseRect.setBgColor(0xFFFFFF)
    self.carac = c
    M5TextBox(self.posXCase + self.posTextX, self.posYCase + self.posTextY, self.carac, lcd.FONT_DejaVu24, 0x000000, rotate=0)
  
  def updatePosInBox(self, x, y):
    if self.on:
      self.caseRect.setBgColor(0xFF0000)
    else:
      self.caseRect.setBgColor(0xFFFFFF)
    self.posTextX = x
    self.posTextY = y
    M5TextBox(self.posXCase + x, self.posYCase + y, self.carac, lcd.FONT_DejaVu24, 0x000000, rotate=0)
  
  def hide(self):
    self.caseRect.setBgColor(0xFFFFFF)
    self.caseRect.hide()
  
  def show(self):
    self.getOff()
    
