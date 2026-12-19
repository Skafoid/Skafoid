import pyautogui
from pyautogui import locateOnScreen
import pygetwindow as gw
import time
import pymsgbox



def testEmpty(img, conf=.7):
    try:
        if locateOnScreen(img, confidence=0.7):
            print('testEmpty - Изображение найдено')
            return True
        else:
            print('testEmpty - !!! НЕ найдено изображение !!!')
            return False
    except:
        print('testEmpty - !!! Ошибка изображения !!!')
        return False

def trapLider(x = 1040):
    time.sleep(3)

    while testEmpty('image/TrapEmptyLider.jpg', conf=.7) and x > 400:

        pyautogui.moveTo(x, 570, duration=0.5)
        pyautogui.dragTo(850, 250, duration=0.5)
        print('УСПЕХ ловушка Лидер')
        time.sleep(.5)
        x -= 40
        time.sleep(2)  # Добавил для проверки ловушки


trapLider()