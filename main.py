
"""
main.py 

Auteur : Valentin BOISSET
Date : 2025-06
"""

from m5stack import *
from m5ui import *
from uiflow import *
import wifiCfg
from machine import *
import time

from apps.screen import *
from apps.battery import *
from apps.keyboard import *
from apps.dropDownList import *
from apps.wifi import *
from apps.ambient import *
from apps.box import *
from apps.numbers import *

def loginWifi():
  global textMDP
  global afficher
  global login
  textMDP = text
  afficher = False
  textBoxToEnter.hide()
  KeyBoard.hideClavier()
  textBox.hide()
  
  connectingFirstLine.setText("Connection to wifi...")
  wifiCfg.doConnect(textSSID, textMDP)
  if wifiCfg.wlan_sta.isconnected():
    connectingFirstLine.setText("Connection established")
  else:
    connectingFirstLine.setText("Connection failed")
  wait(3)
  connectingFirstLine.hide()
  
  saveWifiConfig(textSSID, textMDP)
  login = True

def saveWifiConfig(ssid, password):
  with open('wifi_config.txt', 'w') as f:
    f.write(str(ssid) + "\n" + str(password) + "\n")
    f.close()

def loadWifiConfig():
  try:
    with open('wifi_config.txt', 'r') as f:
      ssid = f.readline().strip()
      password = f.readline().strip()
      return ssid, password
  except:
    return "", ""
    
def resetWifiConfig():
  saveWifiConfig("", "")
  
def tryConnectionWifi():
  
  connectingFirstLine.setText("Do you want to be")
  connectingSecondLine.setText("connected to wifi ?")
  
  connectingFirstLine.show()
  connectingSecondLine.show()
  
  caseYes.show()
  caseNo.show()
  
  response = False
  wantToBeConnected = False
  
  while not(response):
    if btnA.isPressed():
      response = True
      wantToBeConnected = True
    elif btnC.isPressed():
      response = True
      wantToBeConnected = False
  
  tryConnectionWifiSec(wantToBeConnected)
  
def tryConnectionWifiSec(wantToBeConnected):
  
  caseYes.show()
  caseNo.show()
  
  if not(wantToBeConnected):
    connectingFirstLine.hide()
    connectingSecondLine.hide()
    caseYes.hide()
    caseNo.hide()
  else:
    
    connectingFirstLine.setText("Do you want to be")
    connectingSecondLine.setText("connected with the")
    connectingThirdLine.setText("previous wifi ?")
    
    connectingFirstLine.show()
    connectingSecondLine.show()
    connectingThirdLine.show()
    
    response = False
    wantToPrevious = False
    
    while not(response):
      if btnA.isPressed():
        response = True
        wantToPrevious = True
      elif btnC.isPressed():
        response = True
        wantToPrevious = False
    
    caseYes.hide()
    caseNo.hide()
    
    connectingSecondLine.hide()
    connectingThirdLine.hide()
    
    connected = False
    
    if wantToPrevious:
  
      wifiSSID, wifiPSW = loadWifiConfig()
      
      connectingFirstLine.setText("Connection to wifi...")
      wait(3)
      
      if wifiSSID and wifiPSW:
        wifiCfg.doConnect(wifiSSID, wifiPSW)
        
        if wifiCfg.wlan_sta.isconnected():
          connected = True
          connectingFirstLine.setText("Connection established")
        else:
          connectingFirstLine.setText("Connection failed")
        wait(3)
    
    connectingFirstLine.hide()
    
    if not(connected):
      global textSSID
      global posInText
      global text
      
      connectingFirstLine.hide()
      
      listeDeroulante.show()
      
      while True:
        if btnC.isPressed():
          listeDeroulante.moveForward()
          wait(0.2)
        elif btnA.isPressed():
          listeDeroulante.moveBackward()
          wait(0.2)
        elif btnB.isPressed():
          textSSID = listeDeroulante.getInside()
          wait(0.2)
          break
      
      listeDeroulante.hide()
      
      textBoxToEnter.setText("PASS :")
      textBoxToEnter.show()
      textBox.setPosition(120)
      textBox.setText("")
      textBox.show()
    
      KeyBoard.showClavier()
      
      while not(login):
        if btnA.isPressed():
          KeyBoard.deplace(-1)
          wait(0.2)
        elif btnC.isPressed():
          KeyBoard.deplace(1)
          wait(0.2)
        elif btnB.isPressed():
          posInText, text = KeyBoard.action(posInText, text, textBox, loginWifi, afficher)
          wait(0.3)

def voltageIsSet():
  global numberSet
  global numberVoltage
  textBoxToEnter.hide()
  textBox.hide()
  numbers.hideClavier()
  try:
    numberVoltage = float(text)
  except:
    numberVoltage = 0
  numberSet = True

def setVoltage():
  
  global posInText
  global text
  
  text = ""
  posInText = 0
  
  textBoxToEnter.setText("Limit in V :")
  textBoxToEnter.show()
  textBox.setPosition(200)
  textBox.setText("")
  textBox.show()
  
  numbers.showClavier()
  
  if numbers.positionClavier != 0:
    numbers.deplace(-(numbers.positionClavier))
  
  while not(numberSet):
    if btnA.isPressed():
      numbers.deplace(-1)
      wait(0.2)
    elif btnC.isPressed():
      numbers.deplace(1)
      wait(0.2)
    elif btnB.isPressed():
      posInText, text = numbers.action(posInText, text, textBox, voltageIsSet)
      wait(0.3)

cal_adc  = [99, 304, 510, 717, 923, 1132, 1338, 1546, 1753, 1958, 2168, 2372, 2582, 2790, 2996, 3207, 3415, 3628, 3837, 4044]  # valeurs brutes ADC
cal_volt = [0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1, 1.05] # tensions réelles correspondantes

def interpolate(x, x0, y0, x1, y1):
    return y0 + (x - x0) * (y1 - y0) / (x1 - x0)

def adc_to_voltage(adc_val):
    if adc_val <= cal_adc[0]:
        return 0
    if adc_val >= cal_adc[-1]:
        return 1100

    for i in range(len(cal_adc) - 1):
        if cal_adc[i] <= adc_val <= cal_adc[i+1]:
            return interpolate(adc_val, cal_adc[i], cal_volt[i], cal_adc[i+1], cal_volt[i+1])
        
    return -1

def readVoltage(samples = 500):
  result = 0 
  for _ in range(samples):
    result += adc.read()
  return adc_to_voltage(result // samples)

def main():
  
  global numberSet
  
  tryConnectionWifi()
  ecran.show()
  batterie.show()
  wifi.show()
  
  g2IsHigh = False
  g5IsHigh = False
  
  press_start_time = None
  is_pressed = False
  
  sending = False
  
  firstNumberSet = True
  voltageOver = False
  
  lastWifiCheck = True
  
  while True:
    
    batterie.updateBatteryLevel()
    wifi.updateWifiSymbol()
    
    voltage = readVoltage()
    volageText.setText("{:.3f} V".format(voltage))
    
    wait(0.2)
    
    if not(lastWifiCheck == wifiCfg.wlan_sta.isconnected()):
      if wifiCfg.wlan_sta.isconnected():
        caseMidle.updateCarac("SEND")
      else:
        sending = False
        caseMidle.updateCarac("WIFI")
      lastWifiCheck = wifiCfg.wlan_sta.isconnected()
      
    
    if numberSet:
      
      if voltage > numberVoltage:
        voltageOver = True 
      
      if voltageOver:
        speaker.tone(5000, 0)
        
      if firstNumberSet:
        volageLimitSet.setText("SET : " + str(numberVoltage))
        caseLeft.updateCarac("UNSET")
        caseLeft.updatePosInBox(10, 10)
        firstNumberSet = False
      
    if btnA.isPressed() and not(is_pressed):
      if numberSet:
        numberSet = False
        voltageOver = False
        speaker.tone(0, 1)
        volageLimitSet.setText("SET : --")
        caseLeft.updateCarac("SET")
        caseLeft.updatePosInBox(20, 10)
        firstNumberSet = True
      else:
        ecran.hide()  
        batterie.hide()
        wifi.hide()
        
        setVoltage()
      
        ecran.show()
        batterie.show()
        wifi.show()
        
    if btnB.isPressed() and not(is_pressed):
      if wifiCfg.wlan_sta.isconnected():
        if sending:
          caseMidle.updateCarac("SEND")
        else:
          caseMidle.updateCarac("STOP")
        sending = not(sending)
      else:
        ecran.hide()
        batterie.hide()
        wifi.hide()
        
        tryConnectionWifiSec(True)
        
        ecran.show()
        batterie.show()
        wifi.show()
      
    if btnC.isPressed():
      if not(is_pressed):
        press_start_time = time.ticks_ms()
        is_pressed = True
    else:
      if is_pressed:
        if time.ticks_diff(time.ticks_ms(), press_start_time) >= 1000:
          
          ecran.hide()
          batterie.hide()
          wifi.hide()
          
          connectingFirstLine.setText("Reverse G5.")
          connectingFirstLine.show()
          if g5IsHigh:
            g5.off()
          else:
            g5.on()
          g5IsHigh = not(g5IsHigh)
          wait(5)
          connectingFirstLine.hide()
          
          ecran.show()
          batterie.show()
          wifi.show()
        
        else:
          ecran.hide()
          batterie.hide()
          wifi.hide()
          
          connectingFirstLine.setText("Reverse G5 for 5s.")
          connectingFirstLine.show()
          g2.off()
          if g5IsHigh:
            g5.off()
          else:
            g5.on()
          wait(5)
          if g5IsHigh:
            g5.on()
          else:
            g5.off()
          connectingFirstLine.hide()
          
          if g2IsHigh:
            g2.on()
          
          ecran.show()
          batterie.show()
          wifi.show()
      
        is_pressed = False
        
        
    if sending and wifiCfg.wlan_sta.isconnected():
      am.send({"d1" : voltage})
      

setScreenColor(0xFFFFFF)

connectingFirstLine  = M5TextBox(15, 15, "", lcd.FONT_DejaVu24, 0xFF0000, rotate=0)
connectingSecondLine = M5TextBox(15, 45, "", lcd.FONT_DejaVu24, 0xFF0000, rotate=0)
connectingThirdLine  = M5TextBox(15, 75, "", lcd.FONT_DejaVu24, 0xFF0000, rotate=0)

caseYes = Box(0, 200, 106, 40, "YES")
caseNo = Box(214, 200, 106, 40, "NO")

caseYes.hide()
caseNo.hide()

listeDeroulante = DropDownList()
KeyBoard = KeyBoard()
numbers = Numbers(0, 96)

textSSID = ""

textBoxToEnter = M5TextBox(35, 30, "PASS :", lcd.FONT_DejaVu24, 0x000000, rotate=0)
textBoxToEnter.hide()
textBox = M5TextBox(120, 30, "", lcd.FONT_DejaVu24, 0x000000, rotate=0)
textBox.hide()

text = ""
textMDP = ""

posInText = 0
afficher = False
login = False

numberVoltage = 0
numberSet = False

voltageDeltaMin = 0.001

volageText = M5TextBox(170, 150, "", lcd.FONT_DejaVu24, 0x000000, rotate=0)
explanationText = M5TextBox(115, 114, "voltage measured :", lcd.FONT_DejaVu18, 0x000000, rotate=0)
volageLimitSet = M5TextBox(115, 180, "SET : --", lcd.FONT_Default, 0x000000, rotate=0)
caseLeft = Box(0, 200, 106, 40, "SET")
caseLeft.updatePosInBox(20, 10)
caseMidle = Box(106, 200, 108, 40, "SEND")
caseRight = Box(214, 200, 106, 40, "HEAT")

caseLeft.updatePosInBox(20, 10)
caseMidle.updatePosInBox(20, 10)
caseRight.updatePosInBox(20, 10)

ecran = Screen([M5Img(6, 35, "res/logoEnsimag.png", True),
               M5Img(6, 85, "res/logoOka.png", True),
               M5Img(6, 160, "res/logoTecnis.png", True),
               M5Img(115, 35, "res/logoAemt.png", True),
               M5Rect(0, 32, 320, 1, 0xFFFFFF, 0x000000),
               M5Rect(0, 32, 320, 1, 0xFFFFFF, 0x000000),
               M5Rect(106, 100, 214, 101, 0xFFFFFF, 0x000000),
               M5Rect(105, 100, 1, 101, 0xFFFFFF, 0x000000),
               explanationText,
               volageText,
               volageLimitSet,
               caseLeft,
               caseMidle,
               caseRight
               ])
batterie = Battery()
wifi = Wifi()

ChannelId = 92095
writeKey  = "2f915466e1f9b205"
readKey   = "23262c4732706939"
userKey   = "1ee7841eaa28bc7725"

am = Ambient(ChannelId, writeKey, readKey, userKey)

g5 = Pin(5, Pin.OUT)
g2 = Pin(2, Pin.OUT)
adc = ADC(Pin(36))

adc.width(ADC.WIDTH_12BIT)
adc.atten(ADC.ATTN_0DB)

speaker.setVolume(5)

main()


