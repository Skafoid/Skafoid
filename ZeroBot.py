#Zero Bot Bunker
import pyautogui
from pyautogui import locateOnScreen
import pygetwindow as gw
import time
import pymsgbox


def activwindow(nameProc):
    win = gw.getWindowsWithTitle(nameProc)[0]
    win.restore()
    win.resizeTo(1200, 800)
    win.moveTo(0,0)

def pressStart(button):
    try:
        lider = pyautogui.locateOnScreen(button, confidence=0.70)
        if lider:
            print("Лидер найден")
            return
    except:
        print('Лидер не определен')

def changeStart():
    activwindow('Zero City')
    press_battle_confidence('image/Invaite.jpg', 0.7)
    press_battle_confidence('image/InvaiteLider.jpg', 0.7)

    press_battle_confidence('image/Begin.jpg', 0.7)
    press_battle_confidence('image/GoKey.jpg', 0.7)

    press_battle_confidence('image/Confirm.jpg', 0.7)
    press_battle_confidence('image/ConfirmLider.jpg', 0.7)

def press_battle_confidence(button, conf=.7, *args):
    try:
        center = pyautogui.locateCenterOnScreen(button, confidence=conf, region=(0, 0, 1200, 800))
        if center:
            pyautogui.click(center)

            return eval(*args)
    except Exception as e:
        print(e, '!!!!!!!!!!!')

def start():
    activwindow('Zero City')
    result = pymsgbox.confirm('Выберите текущий статус', 'Подтверждение', buttons=['Вы лидер', 'Вы не лидер', 'Не выбран'])
    if result == 'Вы лидер':
        lider_action()
    if result == 'Вы не лидер':
        no_lider_action()
    if result == 'Не выбран':
        bunkerStart()


def bunkerStart():
    while True:
        time.sleep(.5)
        press_battle_confidence('image/InvaiteLider.jpg')
        time.sleep(.5)
        press_battle_confidence('image/Begin.jpg')
        time.sleep(.5)
        press_battle_confidence('image/GoKey.jpg')
        time.sleep(.5)
        press_battle_confidence('image/InvaiteLider.jpg')
        press_battle_confidence('image/Confirm.jpg')

        if testEmpty('image/lider.jpg', conf=.9):
            print('Вы лидер')
            lider_action()

        elif testEmpty('image/Notlider.jpg', conf=.9):
            print('Вы не лидер')
            no_lider_action()

        time.sleep(2)
        print('Повторный старт')


def bunkerEnd():
    press_battle_confidence('image/EndNl.jpg', 0.99)
    time.sleep(2)
    press_battle_confidence('image/Yes.jpg', 0.9)
    time.sleep(3)
    bunkerStart()

def testEmpty(img, conf=.7):
    try:
        if locateOnScreen(img, confidence=conf):
            print('Изображение найдено')
            return True
        else:
            print('!!! НЕ найдено изображение !!!')
            return False
    except:
        print('!!! Ошибка изображения !!!')
        return False


# ============= Спец точки ===============

def libraLider():
    time.sleep(1)
    press_battle_confidence('image/LibraGo.jpg', 0.9)

    time.sleep(2)
    while testEmpty('image\LibraLiderChange.jpg') and testEmpty('image\LibraReady.jpg'):
        x, y = pyautogui.position()
        print(x, y)
        pyautogui.click(x, y-50)
        time.sleep(2)
        press_battle_confidence('image/LibraEnd.jpg', 0.9)
        time.sleep(0.5)
        press_battle_confidence('image/Ready.jpg', 0.9)
        time.sleep(1)

    while testEmpty('image/LibraEndChange.jpg'):
        press_battle_confidence('image/LibraEndChange.jpg', 0.7)
        time.sleep(1)

    press_battle_confidence('image/LibraClose.jpg', 0.9)


def libraNolider():
    time.sleep(2)
    # press_battle_confidence('image/LibraGo.jpg', 0.9)

    while testEmpty('image/LibraChange.jpg') and testEmpty('image/LibraGamerWait.jpg'):
        print('LIBRA LIDER Старт....')
        time.sleep(3)

        pyautogui.click(850, 350)
        time.sleep(1)
        press_battle_confidence('image/LibraEnd.jpg', 0.9)
        time.sleep(1)
        press_battle_confidence('image/Ready.jpg', 0.9)
        time.sleep(1)

    while testEmpty('image/LibraEndChange.jpg'):
        press_battle_confidence('image/LibraEndChange.jpg', 0.7)
        time.sleep(1)

    press_battle_confidence('image/LibraClose.jpg', 0.9)()
    time.sleep(1)


def trapNoLider(x = 1040):
    time.sleep(1)

    while testEmpty('image/TrapEmpty.jpg', conf=.85) and x > 400:

        pyautogui.moveTo(x, 570, duration=0.5)
        pyautogui.dragTo(850, 250, duration=0.5)
        print('УСПЕХ ловушка NL')
        time.sleep(.5)
        x -= 40
        time.sleep(1) # Добавил для проверки ловушки

    press_battle_confidence('image/TrapReady.jpg', 0.7)
    time.sleep(1)

    while testEmpty('image/TrapEndChangeLider.jpg'):
        press_battle_confidence('image/TrapEndChangeLider.jpg', 0.7)
        time.sleep(1)

    press_battle_confidence('image/TrapReady.jpg', 0.7)


def trapLider(x = 1040):
    time.sleep(1)

    while testEmpty('image/TrapEmpty.jpg',conf=.7) and x > 400:

        pyautogui.moveTo(x, 570, duration=0.5)
        pyautogui.dragTo(850, 250, duration=0.5)
        print('УСПЕХ ловушка Лидер')
        time.sleep(.5)
        x -= 40
        time.sleep(2)  # Добавил для проверки ловушки

    press_battle_confidence('image/TrapReady.jpg', 0.7)
    time.sleep(1)

    print('Выход из ловушки Лидер')

    if testEmpty('image/TrapEmpty.jpg',conf=.7):
        print("*** Перезапуск ловушки лидера ***")
        time.sleep(3)

    while testEmpty('image/TrapEndChangeLider.jpg'):
        press_battle_confidence('image/TrapEndChangeLider.jpg', 0.7)
        time.sleep(1)

    press_battle_confidence('image/TrapReady.jpg', 0.7)
    time.sleep(1)
    press_battle_confidence('image/TrapEndChangeLider.jpg', 0.7)
    time.sleep(1)
    press_battle_confidence('image/TrapClose.jpg', 0.7)
    pyautogui.click(30, 30)
    print('Выход в основной цикл')


def copyCat():
    press_battle_confidence('image/GoThere.jpg', 0.9)
    time.sleep(1)
    press_battle_confidence('image/CloseSecret', 0.9)


def devisionLider(x=1040):
    time.sleep(1)
    press_battle_confidence('image/DevisionGoThere.jpg', 0.7)
    time.sleep(2)
    press_battle_confidence('image/DevisionCommand.jpg', 0.7)
    time.sleep(2)
    print(testEmpty('image/DevisionEmpty.jpg'))
    while testEmpty('image/DevisionEmpty.jpg') and x > 400:

        pyautogui.moveTo(x, 565, duration=.5)
        pyautogui.dragTo(700, 250, duration=0.7)
        x -= 60
        time.sleep(1)

    press_battle_confidence('image/Ready.jpg', 0.9)
    time.sleep(1)

    while testEmpty('image/DevisionWait.jpg'):
        press_battle_confidence('image/DevisionEndLider.jpg', 0.9)
        time.sleep(2)

    press_battle_confidence('image/DevisionInBattle.jpg', 0.9)
    time.sleep(1)
    press_battle_confidence('image/GoHome.jpg', 0.7)


def devision_no_lider(x):
    print('Devision NL Start')
    time.sleep(1)
    pyautogui.click(800, 115)
    time.sleep(1)

    while testEmpty('image/DevisionEmpty.jpg') and x > 400:

        pyautogui.moveTo(x, 550, duration=.5)
        pyautogui.dragTo(700, 250, duration=0.7)
        x -= 40
        time.sleep(1)

    press_battle_confidence('image/Ready.jpg', 0.9)
    time.sleep(1)

    while testEmpty('image/DevisionWait.jpg'):
        press_battle_confidence('image/DevisionEndLider.jpg', 0.9)
        time.sleep(2)

    press_battle_confidence('image/DevisionInBattle.jpg', 0.9)
    time.sleep(1)
    press_battle_confidence('image/GoHome.jpg', 0.7)

# ============================================

def lider_action():

    # ============== Ты лидер! =============

    while True:

        changeStart()
        #
        press_battle_confidence('image/OnKarta.jpg', 0.9)
        press_battle_confidence('image/PointSetLider.jpg', 0.9)
        press_battle_confidence('image/BossLider.jpg', 0.9)

        # Специальные точки
        press_battle_confidence('image/LibraLider.jpg', 0.7, 'libraLider()')
        press_battle_confidence('image/Devision.jpg', 0.7, "devisionLider()")
        press_battle_confidence('image/Trap.jpg', 0.7, 'trapLider()')
        press_battle_confidence('image/CopyCat.jpg', 0.7, 'copyCat()')


        press_battle_confidence('image/GoThereNL.jpg', 0.9)
        time.sleep(.3)
        press_battle_confidence('image/PlaceBest.jpg', 0.9)
        time.sleep(.3)
        press_battle_confidence('image/PlaceBest.jpg', 0.9)
        time.sleep(1)
        press_battle_confidence('image/Ready.jpg', 0.9)
        press_battle_confidence('image/FastBattle.jpg', 0.7)
        press_battle_confidence('image/InButtle.jpg', 0.9)
        time.sleep(1)
        press_battle_confidence('image/GoHome1.jpg', 0.7)
        press_battle_confidence('image/CloseSecret.jpg', 0.7)
        press_battle_confidence('image/Cutter.jpg', 0.7)

        # ===================

        press_battle_confidence('image/GoThere.jpg', 0.9)

        time.sleep(2)

        # End bunker
        if pyautogui.pixelMatchesColor(1150, 760, (233, 220, 0), tolerance=10):
            changeStart()
            print("Пиксель примерно желтый")
            press_battle_confidence('image/End.jpg', 0.99, 'bunkerEnd()')

        print ('Ход лидера')


def no_lider_action():

    while True:

        # ============== Не лидер =================
        changeStart()
        #
        press_battle_confidence('image/OnKarta.jpg', 0.9)

        #
        press_battle_confidence('image/GoThereNL1.jpg', 0.7)

        time.sleep(.3)
        press_battle_confidence('image/PlaceBest.jpg', 0.9)
        time.sleep(.3)
        press_battle_confidence('image/PlaceBest.jpg', 0.9)
        time.sleep(.3)
        press_battle_confidence('image/Ready.jpg', 0.9)
        time.sleep(.3)
        press_battle_confidence('image/FastBattle.jpg', 0.7)

        press_battle_confidence('image/InBattleNl.jpg', 0.7)
        time.sleep(.3)

        press_battle_confidence('image/GoHome1.jpg', 0.9)
        press_battle_confidence('image/CloseSecret.jpg', 0.7)


        press_battle_confidence('image/LibraNL.jpg', 0.7, 'libraNolider()')
        press_battle_confidence('image/DevisionNL.jpg', 0.7, 'devision_no_lider(1030)')
        press_battle_confidence('image/TrapChange.jpg', 0.7, 'trapNoLider(1030)')
        press_battle_confidence('image/TrapClose.jpg', 0.7)
        press_battle_confidence('image/Cutter.jpg', 0.7)

        # End bunker
        if pyautogui.pixelMatchesColor(1150, 760, (233, 220, 0), tolerance=10):
            press_battle_confidence('image/End.jpg', 0.99, 'bunkerEnd()')

        print ('Ход не лидера')






if __name__=='__main__':
    start()



# libraNolider()

# devisionLider(1030)

# devision_no_lider(1030)

# trapNoLider()