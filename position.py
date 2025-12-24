from pynput import mouse

def on_click(x,y, clicked):
    if clicked:
        print(x, y)
        return False

with mouse.Listener(on_click=on_click)as listener:
    listener.join()