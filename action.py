import pyautogui

class ActionEngine:
    def click(self, x, y):
        pyautogui.click(x, y)

    def type_text(self, text):
        pyautogui.write(text)
    
    def press_key(self, key):
        pyautogui.press(key)
