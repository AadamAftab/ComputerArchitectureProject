OPCODES = {
    "NOP": 0,
    "LOAD": 1,
    "STORE": 33,
    "ADD": 5,
    "SUB": 6,
    "ADD*": 7,     # indirect add
    "JUMP": 13,
    "JUMP+": 15,
    "HALT": 255
}

MASK40 = (1 << 40) - 1


def clean(line):
    if ";" in line:
        line = line.split(";")[0]
    return line.strip()


def encode(op, addr):
    return ((op & 0xFF) << 12) | (addr & 0xFFF)


def assemble():
    with open("assembly.txt") as f:
        lines = [clean(l) for l in f if clean(l)]

    instr_lines = []
    data_lines = []

    for line in lines:
        if ":" in line and line.split(":")[0].strip().isdigit():
            data_lines.append(line)
        else:
            instr_lines.append(line)

    instructions = []

    for line in instr_lines:
        halves = [h.strip() for h in line.split("|")]

        for h in halves:
            tokens = h.split()
            op = tokens[0]

            if op == "HALT":
                instructions.append(encode(OPCODES["HALT"], 0))

            elif op == "NOP":
                instructions.append(encode(OPCODES["NOP"], 0))

            elif len(tokens) == 2:
                addr = int(tokens[1][2:-1])
                instructions.append(encode(OPCODES[op], addr))

            else:
                raise ValueError(f"Invalid instruction: {h}")

    memory = [0] * 1000

    pc = 0
    i = 0
    while i < len(instructions):
        left = instructions[i]
        right = instructions[i + 1] if i + 1 < len(instructions) else None

        left_bits = left if left is not None else 0
        right_bits = right if right is not None else 0

        memory[pc] = ((left_bits << 20) | right_bits) & MASK40
        pc += 1
        i += 2

    for line in data_lines:
        addr, val = line.split(":")
        memory[int(addr.strip())] = int(val.strip()) & MASK40

    with open("binary.txt", "w") as f:
        for word in memory:
            f.write(format(word, "040b") + "\n")

    print("Assembly successful!")


if __name__ == "__main__":
    assemble()
