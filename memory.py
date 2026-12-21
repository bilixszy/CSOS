ram=[0]*4096

def write(address, value):
    if value >255 or value <0:
        print("数据错误")
    elif address >= 4096 or address < 0:
        print("地址错误")
    else:
        ram[address] = value

def read(address):
    if address >=4096 or address <0:
        print("地址错误")
    else:
        return ram[address]



# write(0, 255)
# write(4095, 255)
# write(4096, 1)
# write(-1, 1)
# write(10, 256)
