import sys
from panic import *

disk = sys.argv[1]
try:
	mem = [0 for i in range(int(sys.argv[2]))]
	memsize = int(sys.argv[2])

except IndexError:
	mem = [0 for i in range(1024)]
	memsize = 1024

with open(disk, "rb") as f:
	boot = f.read()

for i in range(min(256, len(boot))):
	mem[i] = boot[i]

print(mem)

IP = 0x0000
IPCHNGTBL = [5]
regmem = {}
while True:
	OPCODE = mem[IP]
	OPERANDS = mem[IP+1:IP+IPCHNGTBL[OPCODE]]
	print(OPCODE, OPERANDS)
	IP += IPCHNGTBL[OPCODE]
	if IP >= memsize:
		raise HypervisorPanic("IP WENT ABOVE MEMORY SIZE", 1)

