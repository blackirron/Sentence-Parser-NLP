ROOT = "ROOT"

class PartialParser(object):
	def __init__(self, sentence):
		self.stack = [ROOT]
		self.buffer = sentence[:]
		self.dependencies = []
	
	def parse_step(self, transition):

		if transition == "S":
			self.stack.append(self.buffer.pop(0))

		elif transition == "LA":
			self.dependencies.append((self.stack[-1], self.stack[-2]))
			self.stack.pop(-2)

		elif transition == "RA":
			self.dependencies.append((self.stack[-2], self.stack[-1]))
			self.stack.pop(-1)

		else:
			 print("Invalid transition entry")


# Test sentence
sentence = ["I", "go"]

parser = PartialParser(sentence)

print("Initial:")
print("Stack:", parser.stack)
print("Buffer:", parser.buffer)
print("Dependencies:", parser.dependencies)

# Step 1: SHIFT
parser.parse_step("S")
print("\nAfter SHIFT:")
print("Stack:", parser.stack)
print("Buffer:", parser.buffer)
print("Dependencies:", parser.dependencies)

# Step 2: SHIFT
parser.parse_step("S")
print("\nAfter SHIFT:")
print("Stack:", parser.stack)
print("Buffer:", parser.buffer)
print("Dependencies:", parser.dependencies)

# Step 3: LEFT-ARC
parser.parse_step("LA")
print("\nAfter LEFT-ARC:")
print("Stack:", parser.stack)
print("Buffer:", parser.buffer)
print("Dependencies:", parser.dependencies)

# Step 4: RIGHT-ARC
parser.parse_step("RA")
print("\nAfter RIGHT-ARC:")
print("Stack:", parser.stack)
print("Buffer:", parser.buffer)
print("Dependencies:", parser.dependencies)
