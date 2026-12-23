import tkinter as tk
import cpu
import memory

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



update_lights()
def step_cpu():
    cpu.step()
    update_lights()

step_button = tk.Button(
    root,
    text="STEP",
    font=("Consolas", 14),
    bg="#555555",
    fg="white",
    width=10,
    command=step_cpu
)

step_button.pack()

memory.write(0, 0x01)  # LDI
memory.write(1, 170)

memory.write(2, 0x01)  # LDI
memory.write(3, 85)

memory.write(4, 0x01)  # LDI
memory.write(5, 255)

memory.write(6, 0xFF)  # HLT

update_lights()

root.mainloop()


