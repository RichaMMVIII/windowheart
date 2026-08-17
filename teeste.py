import tkinter as tk
import time

#X683, Y384
#20, 10

isAnim = True
time = 500
x = 620
y = 300
mx1 = 0
mx2 = 0

bol = 1
cont = 0

#def on_click():
    # Update the text label dynamically when the button is clicked
    #label.config(text="Button Clicked!")

# 1. Initialize the main root window

while isAnim == True:
    root = tk.Tk()
    root.title("1")
    root.geometry("10x100")
    root.geometry(f"+{(x-220)+(mx2*bol)}+{y}")
    root.after(f"{time}", root.destroy)



    root = tk.Tk()
    root.title("2")
    root.geometry("10x100")
    root.geometry(f"+{(x-110)+(mx1*bol)}+{y-110}")
    root.after(f"{time}", root.destroy)
    
    root = tk.Tk()
    root.title("3")
    root.geometry("10x100")
    root.geometry(f"+{(x-110)+(mx1*bol)}+{y}")
    root.after(f"{time}", root.destroy)

    root = tk.Tk()
    root.title("4")
    root.geometry("10x100")
    root.geometry(f"+{(x-110)+(mx1*bol)}+{y+110}")
    root.after(f"{time}", root.destroy)



    root = tk.Tk()
    root.title("5")
    root.geometry("10x100")
    root.geometry(f"+{x}+{300}")
    root.after(f"{time}", root.destroy)

    root = tk.Tk()
    root.title("6")
    root.geometry("10x100")
    root.geometry(f"+{x}+{410}")
    root.after(f"{time}", root.destroy)

    root = tk.Tk()
    root.title("7")
    root.geometry("10x100")
    root.geometry(f"+{x}+{520}")
    root.after(f"{time}", root.destroy)



    root = tk.Tk()
    root.title("8")
    root.geometry("10x100")
    root.geometry(f"+{(x+110)+(mx1*bol*-1)}+{y-110}")
    root.after(f"{time}", root.destroy)

    root = tk.Tk()
    root.title("9")
    root.geometry("10x100")
    root.geometry(f"+{(x+110)+(mx1*bol*-1)}+{y}")
    root.after(f"{time}", root.destroy)

    root = tk.Tk()
    root.title("10")
    root.geometry("10x100")
    root.geometry(f"+{(x+110)+(mx1*bol*-1)}+{y+110}")
    root.after(f"{time}", root.destroy)




    root = tk.Tk()
    root.title("11")
    root.geometry("10x100")
    root.geometry(f"+{(x+220)+(mx2*bol*-1)}+{y}")
    root.after(f"{time}", root.destroy)

    
    root.mainloop()

    mx2 += 20
    mx1 += 10
    cont += 1
    print(cont)
    print(mx1)
    print({(x+220)+(mx2*bol*-1)+y})
    
    while cont > 22 and cont < 44:
        bol = -1
        mx2 += 20
        mx1 += 10
        cont += 1
    if cont==44:
        bol = 1
        cont = 0
        mx1 = 0
        mx2 = 0
        


# 2. Add a text label widget
#label = ttk.Label(root, text="Hello, World!")
#label.pack(pady=10)  # Use pack geometry manager with vertical padding

# 3. Add an interactive button widget
#button = ttk.Button(root, text="Click Me", command=on_click)
#button.pack(pady=5)

# 4. Start the application event loop

