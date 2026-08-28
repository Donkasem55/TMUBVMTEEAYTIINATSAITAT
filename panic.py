class HypervisorPanic(Exception):
	def __init__(self, msg: str, err: int):
		super().__init__(f"ERROR CODE: {str(err)}\nERROR MESSAGE: {msg}")

class KernelPanic(Exception):
	pass
