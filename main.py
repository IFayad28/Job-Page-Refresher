import time as t
import pyautogui

count = 0
x = 2657
y = 426
a = 2723
b = 890
c = 2771
d = 626
def click(time):
    t.sleep(time)
    pyautogui.click(x, y)
    t.sleep(2)
    pyautogui.click(c, d)
    t.sleep(2)
    pyautogui.click(a, b)

while True:
    count += 1
    click(30)
    print(f"Clicked {count} times.")
    print("test")