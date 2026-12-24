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
def create_lights(name, bits, y):
    lights = []

    canvas.create_text(
        50, y + 15,
        text=name,
        fill="white",
        font=("Consolas", 16)
    )

    for i in range(bits):
        x = 100 + i * 50
        light = canvas.create_oval(
            x, y, x + 30, y + 30,
            fill="#493622",
            outline="#111111",
            width=3
        )
        lights.append(light)

    return lights
acc_lights = create_lights("ACC", 8, 30)
ir_lights = create_lights("IR", 8, 100)
mdr_lights = create_lights("MDR", 8, 170)
pc_lights = create_lights("PC", 12, 240)
mar_lights = create_lights("MAR", 12, 310)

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

def set_lights(lights, value):
    bits = len(lights)

    for i in range(bits):
        bit = (value >> (bits - 1 - i)) & 1

        if bit == 1:
            color = "#ff9900"
        else:
            color = "#493622"

        canvas.itemconfig(lights[i], fill=color)

def update_lights():
    set_lights(acc_lights, cpu.ACC)
    set_lights(ir_lights, cpu.IR)
    set_lights(mdr_lights, cpu.MDR)
    set_lights(pc_lights, cpu.PC)
    set_lights(mar_lights, cpu.MAR)

root.mainloop()


