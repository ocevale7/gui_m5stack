from m5stack import *
from m5ui import *
from uiflow import *

from apps.box import *

class KeyBoard:
  
  def __init__(self, x = 0, y = 80):
    
    self.clavierX = 0
    self.clavierY = 0
  
    self.clavierCases = []
    self.caracters = [["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
                      ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
                      ["A", "S", "D", "F", "G", "H", "J", "K", "L"],
                      ["Z", "X", "C", "V", "B", "N", "M", "<<", ">>"],
                      ["Back", "aA", "alt", "Space", "Enter"]
                     ]
                     
    self.caracterSpecial = [["!", '"', "#", "@", "%", "$", "&", "'", "(", ")"],
                            ["*", "+", ",", "-", ".", "/", ":", ";", "<", ">"],
                            ["=", "?", "[", "]", "\\", "^", "_", "`", "{", "}"],
                            ["|", "~", "<<", ">>"],
                            ["Back", "aA", "alt", "Space", "Enter"]
                           ]
    self.caracterCommande = ["<<", ">>", "Back", "aA", "alt", "Space", "Enter"]

    self.positionClavier = 0
    
    self.clavierX = x
    self.clavierY = y
    
    self.upper = True
    self.clavierNormal = True
    self.buildClavier()
    
    self.hideClavier()
  
  def buildClavier(self):
    self.positionClavier = 0
    self.clavierCases = []
    for j in range(len(self.caracters)) :
      lastEndCase = self.clavierX
      for i in range(len(self.caracters[j])):
        
        x = lastEndCase
        y = self.clavierY + j*32
        l = 32
        w = 32

        if (self.caracters[j][i] in ["<<", ">>", "aA", "alt"]):
          l += 16
        elif(self.caracters[j][i] in ["Back"]):
          l += 32
        elif(self.caracters[j][i] in ["Space", "Enter"]):
          l += 48
        
        self.clavierCases.append(Box(
          x, 
          y,
          l,
          w,
          self.caracters[j][i]))
          
        lastEndCase = x + l
    
    self.clavierCases[self.positionClavier].getOn()
  
  def buildClavierSpecial(self):
    self.positionClavier = 0
    self.clavierCases = []
    for j in range(len(self.caracterSpecial)) :
      lastEndCase = self.clavierX
      for i in range(len(self.caracterSpecial[j])):
        
        x = lastEndCase
        y = self.clavierY + j*32
        l = 32
        w = 32
        
        if (self.caracterSpecial[j][i] in ["<<", ">>", "aA", "alt"]):
          l += 16
        elif(self.caracterSpecial[j][i] in ["Back"]):
          l += 32
        elif(self.caracterSpecial[j][i] in ["Space", "Enter"]):
          l += 48
          
        self.clavierCases.append(Box(
          x, 
          y,
          l,
          w,
          self.caracterSpecial[j][i]))
          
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
  
  def cappsLock(self):
    for i in range(len(self.clavierCases)):
      if (not(self.clavierCases[i].carac in self.caracterCommande)):
        if self.upper:
          self.clavierCases[i].updateCarac(self.clavierCases[i].carac.lower())
        else:
          self.clavierCases[i].updateCarac(self.clavierCases[i].carac.upper())
    self.upper = not(self.upper)
          

  def deplace(self, nb):
    self.clavierCases[self.positionClavier].getOff()
    self.positionClavier = (self.positionClavier + nb) % len(self.clavierCases)
    self.clavierCases[self.positionClavier].getOn()
  
  def action(self, posInText, text, textBox, fonction, afficher = True):
    c = self.clavierCases[self.positionClavier].carac
    textAvant = text[:posInText]
    textApres = text[posInText:]

    if c == "aA":
      self.cappsLock()
    elif c == "Back":
      textAvant = textAvant[:-1]
      posInText = max(0, posInText - 1)
      if afficher:
        textBox.setText(textAvant + textApres)
      else:
        textBox.setText("*" * (len(textAvant) + len(textApres)))
    elif c == "Space":
      textAvant += " "
      posInText += 1
      if afficher:
        textBox.setText(textAvant + textApres)
      else:
        textBox.setText("*" * (len(textAvant) + len(textApres)))
    elif c == "<<":
      posInText = max(posInText - 1, 0)
    elif c == ">>":
      posInText = min(posInText + 1, len(text))
    elif c == "alt":
      self.hideClavier()
      if self.clavierNormal:
        self.buildClavierSpecial()
      else:
        self.buildClavier()
      self.clavierNormal = not(self.clavierNormal)
    elif c == "Enter":
      self.hideClavier()
      self.buildClavier()
      fonction()
      clavierNormal = True
      return 0, ""
    else:
      textAvant += c
      posInText += 1
      if afficher:
        textBox.setText(textAvant + textApres)
      else:
        textBox.setText("*" * (len(textAvant) + len(textApres)))
      
    return posInText, textAvant + textApres

