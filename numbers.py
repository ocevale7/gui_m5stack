from m5stack import *
from m5ui import *
from uiflow import *

from apps.box import *

class Numbers:
  
  def __init__(self, x = 0, y = 80):
    
    self.clavierX = 0
    self.clavierY = 0
  
    self.clavierCases = []
    self.caracters = [["1", "2", "3", "4", "5"],
                      ["6", "7", "8", "9", "0"],
                      [".", "<<", ">>", "Back", "Enter"]
                     ]
    self.caracterCommande = [".", "<<", ">>", "Back", "Enter"]

    self.positionClavier = 0
    
    self.clavierX = x
    self.clavierY = y
    
    self.buildClavier()
    
    self.hideClavier()
  
  def buildClavier(self):
    self.positionClavier = 0
    self.clavierCases = []
    for j in range(len(self.caracters)) :
      lastEndCase = self.clavierX
      for i in range(len(self.caracters[j])):
        
        x = lastEndCase
        y = self.clavierY + j*48
        l = 64
        w = 48
        
        if (self.caracters[j][i] in ["."]):
          l -= 16
        elif(self.caracters[j][i] in ["Enter"]):
          l += 16
        
        self.clavierCases.append(Box(
          x, 
          y,
          l,
          w,
          self.caracters[j][i]))
          
        lastEndCase = x + l
    
    self.clavierCases[self.positionClavier].getOn()
  
  def hideClavier(self):
    for c in self.clavierCases:
        c.hide()
  
  def showClavier(self):
    for i in range(len(self.clavierCases)):
      if i == self.positionClavier:
        self.clavierCases[i].getOn()
      else:
        self.clavierCases[i].getOff()
          

  def deplace(self, nb):
    self.clavierCases[self.positionClavier].getOff()
    self.positionClavier = (self.positionClavier + nb) % len(self.clavierCases)
    self.clavierCases[self.positionClavier].getOn()
  
  def action(self, posInText, text, textBox, fonction):
    c = self.clavierCases[self.positionClavier].carac
    textAvant = text[:posInText]
    textApres = text[posInText:]

    if c == "Back":
      textAvant = textAvant[:-1]
      posInText = max(0, posInText - 1)
      textBox.setText(textAvant + textApres)
    elif c == "<<":
      posInText = max(posInText - 1, 0)
    elif c == ">>":
      posInText = min(posInText + 1, len(text))
    elif c == "Enter":
      fonction()
      return 0, ""
    elif c == ".":
      if not("." in text):
        textAvant += c
        posInText += 1
        textBox.setText(textAvant + textApres)
    else:
      textAvant += c
      posInText += 1
      textBox.setText(textAvant + textApres)
      
    return posInText, textAvant + textApres

