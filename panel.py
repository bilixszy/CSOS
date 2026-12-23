import tkinter as tk
import cpu

root = tk.Tk()
root.title("CSOS-8 Control Panel")
root.geometry("800x500")
root.configure(bg="#252525")

canvas = tk.Canvas(root, width=760, height=400,
                   bg="#252525", highlightthickness=0)
canvas.pack()
acc_lights = []

for i in range(8):
    x = 100 + i * 60
    light = canvas.create_oval(
        x, 50, x + 30, 80,
        fill="#493622",
        outline="#111111",
        width=3
    )
    acc_lights.append(light)

canvas.create_text(50, 65, text="ACC",
                   fill="white", font=("Consolas", 16))

def update_lights():
    for i in range(8):
        bit = (cpu.ACC >> (7 - i)) & 1

        if bit == 1:
            color = "#ff9900"
        else:
            color = "#493622"

        canvas.itemconfig(acc_lights[i], fill=color)



cpu.ACC = 100
update_lights()


root.mainloop()


