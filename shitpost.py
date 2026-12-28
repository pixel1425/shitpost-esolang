import sys

filename = sys.argv[1] if len(sys.argv) > 1 else input("file? ")
code = ""

with open(filename, "r") as file:
    for line in file:
        clean_line = line.split("$")[0].strip()
        code += clean_line

pointer = 0
codepointer = 0
tape = [0] * 64
stack = []
print("interpreter output:")

def parse():
    global pointer, codepointer, code, tape, stack
    if(codepointer > len(code)):
        return "Complete"
    else:
        if(code[codepointer] == ">"):
            pointer +=1
        if(code[codepointer] == "<"):
            pointer -=1
        if(code[codepointer] == "+"):
            tape[pointer] += 1
        if(code[codepointer] == "-"):
            tape[pointer] -= 1
        if(code[codepointer] == "."):
            print(chr(tape[pointer]), end="")
        if(code[codepointer] == ","):
            tape[pointer] = ord(input("? "))
        if(code[codepointer] == "["):
            if tape[pointer] == 0:
                depth = 1
                while depth > 0:
                    codepointer += 1
                    if code[codepointer] == "[":
                        depth += 1
                    elif code[codepointer] == "]":
                        depth -= 1
        if(code[codepointer] == "]"):
            if not tape[pointer] == 0:
                depth = 1
                while depth > 0:
                    codepointer -= 1
                    if code[codepointer] == "]":
                        depth += 1
                    elif code[codepointer] == "[":
                        depth -= 1
        if(code[codepointer] == ":"):
            print(tape[pointer])
        if(code[codepointer] == ";"):
            tape[pointer] = int(input("# "))
        if(code[codepointer] == "*"):
            tape[pointer] *= 2
        if(code[codepointer] == "!"):
            tape[pointer] = 0
        if(code[codepointer] == "@"):
            stack.append(tape[pointer])
        if(code[codepointer] == "#"):
            tape[pointer] = stack.pop()



while(codepointer < len(code)):
    parse()
    codepointer += 1

print()
print("debug:")
for i in range(0, len(tape), 8):
    print(*tape[i:i+8])
print()
print("stack:", stack)
