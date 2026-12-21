import memory



def fetch():
    global PC, MAR, MDR, IR, ARR, ZF, CF
    MAR = PC
    MDR = memory.read(MAR)
    IR=MDR
    PC += 1


PC  = 1
MAR = 0
MDR = 123
IR  = 123

memory.write(0, 123)
fetch()
