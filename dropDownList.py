from m5stack import *
from m5ui import *
from uiflow import *
import network

from apps.box import *

class DropDownList:
  
  def __init__(self):
    
    sta_if = network.WLAN(network.STA_IF)
    sta_if.active(True)
    
    wait(1)
    networks = sta_if.scan()
    self.listWifis = []
    self.listCases = []
    
    i = 0
    for net in networks:
      if (i < 4):
        self.listCases.append(Box(0, i*40 + 40, 320, 40, net[0].decode('utf-8')))
      self.listWifis.append(net[0].decode('utf-8'))
      i += 1
    self.name = Box(0, 0, 320, 40, "List wifi available : (" + str(len(self.listWifis)) + ")")
    self.indicationBtnA = Box(0, 200, 106, 40, "Up")
    self.indicationBtnB = Box(106, 200, 108, 40, "Ok")
    self.indicationBtnC = Box(214, 200, 106, 40, "Down")
    self.position = 0
    self.positionAffichage = 0
    
    self.hide()
  
  def show(self):
    self.name.getOff()
    self.indicationBtnA.getOff()
    self.indicationBtnB.getOff()
    self.indicationBtnC.getOff()
    for i in range(len(self.listCases)):
      if i == self.position:
        self.listCases[i].getOn()
      else:
        self.listCases[i].getOff()
  
  def hide(self):
    self.name.hide()
    self.indicationBtnA.hide()
    self.indicationBtnB.hide()
    self.indicationBtnC.hide()
    for c in self.listCases:
      c.hide()
      
  def moveForward(self):
    if self.positionAffichage == 3:
      if self.position != len(self.listWifis) - 1:
        for i in range(4):
          self.listCases[i].updateCarac(self.listWifis[self.position + (i - 2)])
        self.position += 1
      else:
        for i in range(4):
          self.listCases[i].updateCarac(self.listWifis[i])
        self.listCases[3].getOff()
        self.listCases[0].getOn()
        self.position = 0
        self.positionAffichage = 0
    else:
      if self.position != len(self.listWifis) - 1:
        self.listCases[self.positionAffichage].getOff()
        self.listCases[self.positionAffichage + 1].getOn()
        self.position += 1
        self.positionAffichage += 1
      else:
        # TODO
        pass
    
  def moveBackward(self):
    if self.positionAffichage == 0 :
      if self.position != 0:
        for i in range(4):
          self.listCases[i].updateCarac(self.listWifis[self.position + (i - 1)])
        self.position -= 1
      else:
        for i in range(4):
          self.listCases[i].updateCarac(self.listWifis[len(self.listWifis) - 4 + i])
        self.listCases[0].getOff()
        self.listCases[3].getOn()
        self.position = len(self.listWifis) - 1
        self.positionAffichage = 3
    else:
      if self.position != 0:
        self.listCases[self.positionAffichage].getOff()
        self.listCases[self.positionAffichage - 1].getOn()
        self.position -= 1
        self.positionAffichage -= 1
      else:
        # TODO
        pass
  
  def getInside(self):
    return self.listWifis[self.position]



