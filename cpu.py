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
        return "LDI"#立即数加载
    elif IR == 0x02:
        return "LOAD"#读取
    elif IR == 0x03:
        return "STORE"#写入
    elif IR == 0x04:
        return "ADD"#加
    elif IR == 0x05:
        return "SUB"#减
    elif IR == 0x06:
        return "JMP"#跳转
    elif IR == 0xFF:
        return "HLT"#停机
    else:
        print("解码错误")

def execute(instruction):
    global ACC, PC, running, ZF,CF
    if instruction == "NOP":
        pass
    elif instruction == "LOAD":
        address = memory.read(PC)
        ACC = memory.read(address)
        PC += 1
    elif instruction == "STORE":
        address = memory.read(PC)
        memory.write(address, ACC)
        PC += 1
    elif instruction == "ADD":
        address = memory.read(PC)
        result = memory.read(address) + ACC
        CF = int(result > 255)
        ACC = result % 256
        ZF = int(ACC == 0)
        PC += 1
    elif instruction == "SUB":
        address = memory.read(PC)
        result = ACC - memory.read(address)
        CF = int(result<0)
        ACC = result % 256
        ZF = int(ACC == 0)
        PC += 1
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
ZF = 0  # 零标志位
CF = 0  # 进位标志位
running = True


memory.write(0, 0x01)  # LDI
memory.write(1, 5)

memory.write(2, 0x05)  # SUB
memory.write(3, 50)

memory.write(4, 0xFF)  # HLT

memory.write(50, 10)


while running == True:
    fetch()
    instruction =decode()
    execute(instruction)