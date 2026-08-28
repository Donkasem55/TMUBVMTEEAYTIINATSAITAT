#!/usr/bin/python
# turns bytecode source file into flat bytecode binary
import sys

if __name__ == "__main__":
	out = sys.argv[1]
	inps = sys.argv[2:]
	dats = []
	for i in inps:
		with open(i) as f:
			e = f.read().splitlines()
		for j in e:		
			dats.append(j.split(" "))
	
	o = []
	for i in dats:
		x = []
		for j in i:
			if j.startswith("0x"):
				x += [int(j[2:], 16)]
			elif j.startswith("0b"):
				x += [int(j[2:], 2)]
			elif j.startswith("0") and len(j) > 1:
				x += [int(j[1:], 8)]
			else:
				x += [int(j, 10)]

		if x[0] == 0:
			s = [5]
		else:
			s = [0]

		if len(i) not in s:
			print("ERR: INVALID NUMBER OF OPERANDS")
			sys.exit(1)
		else:
			o += x

	with open(out, "wb") as f:
		f.write(bytes(o))
	
