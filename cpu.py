from turtledemo.sorting_animate import instructions1

import memory



def fetch():
    global PC, MAR, MDR, IR, ACC, ZF, CF
    MAR = PC
    MDR = memory.read(MAR)
    IR=MDR
    PC += 1

    # PC 程序计数器  MAR内存地址寄存器 MDR内存数据寄存器 IR指令寄存器 ACC累加器 ZF零标志位 CF进位标志位

def decode():
    if IR == 0x00:
        return "NOP"
    elif IR == 0x01:
        return "LDI"
    elif IR == 0x02:
        return "LOAD"
    elif IR == 0x03:
        return "STORE"
    elif IR == 0x04:
        return "ADD"
    elif IR == 0x05:
        return "SUB"
    elif IR == 0x06:
        return "JMP"
    elif IR == 0xFF:
        return "HLT"
    else:
        print("解码错误")

def execute(instruction):
    global ACC, PC, running
    if instruction == "NOP":
        pass
    elif instruction == "LDI":
        ACC=memory.read(PC)
        PC+=1
    elif instruction == "HLT":
        running=False

PC  = 0
MAR = 0
MDR = 123
IR  = 123
ACC = 0
running = True

memory.write(0, 0x01)  # LDI
memory.write(1, 100)   # 数据
memory.write(2, 0xFF)  # HLT


while running == True:
    fetch()
    instruction =decode()
    execute(instruction)