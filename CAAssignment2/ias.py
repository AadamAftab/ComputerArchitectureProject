MASK40 = (1 << 40) - 1
MASK20 = (1 << 20) - 1
SIGN40 = 1 << 39


def signed40(x):
    x &= MASK40
    if x & SIGN40:
        return x - (1 << 40)
    return x


def bin40(x):
    return format(x & MASK40, "040b")


def bin20(x):
    return format(x & MASK20, "020b")


def decode20(instr):
    opcode = (instr >> 12) & 0xFF
    addr = instr & 0xFFF
    return opcode, addr


def load_memory():
    with open("binary.txt") as f:
        mem = [int(line.strip(), 2) for line in f]

    if len(mem) < 4096:
        mem.extend([0] * (4096 - len(mem)))

    return mem


def print_state(step, PC, IR, MAR, MBR, IBR, AC):
    print(
        f"{step:>4} | "
        f"PC:{PC:>3} | "
        f"IR:{IR:>3} | "
        f"MAR:{MAR:>3} | "
        f"MBR:{signed40(MBR):>6} | "
        f"IBR:{IBR:>6} | "
        f"AC:{signed40(AC):>6}"
    )


def run():
    memory = load_memory()

    PC = 0
    AC = 0
    IR = 0
    MAR = 0
    MBR = 0
    IBR = 0

    step = 1

    print("\n--- EXECUTION TRACE ---")
    print("Step | PC | IR | MAR |   MBR |   IBR |    AC")
    print("------------------------------------------------")

    while True:
        # FETCH
        MAR = PC
        MBR = memory[PC]
        PC += 1

        left = (MBR >> 20) & MASK20
        right = MBR & MASK20

        jumped = False

        def execute(instr):
            nonlocal PC, AC, IR, jumped
            IR, addr = decode20(instr)

            if IR == 0:        # NOP
                pass
            elif IR == 1:      # LOAD
                AC = signed40(memory[addr])
            elif IR == 33:     # STORE
                memory[addr] = AC & MASK40
            elif IR == 5:      # ADD
                AC = signed40(AC + signed40(memory[addr]))
            elif IR == 6:      # SUB
                AC = signed40(AC - signed40(memory[addr]))
            elif IR == 7:      # ADD* indirect
                ea = memory[addr]
                AC = signed40(AC + signed40(memory[ea]))
            elif IR == 13:     # JUMP
                PC = addr
                jumped = True
            elif IR == 15:     # JUMP+
                if AC >= 0:
                    PC = addr
                    jumped = True
            elif IR == 255:    # HALT
                return "HALT"
            return None

        # LEFT instruction
        if left != 0:
            IBR = right
            result = execute(left)
            print_state(step, PC, IR, MAR, MBR, IBR, AC)
            step += 1
            if result == "HALT":
                break
            if jumped:
                continue

        # RIGHT instruction
        if right != 0 and not jumped:
            IBR = 0
            result = execute(right)
            print_state(step, PC, IR, MAR, MBR, IBR, AC)
            step += 1
            if result == "HALT":
                break

    print("\n--- FINAL REGISTER STATE ---")

    print(f"IR  -> {bin20(IR)} ({IR})")
    print(f"MAR -> {bin20(MAR)} ({MAR})")
    print(f"MBR -> {bin40(MBR)}")
    print(f"IBR -> {bin20(IBR)}")
    print(f"AC  -> {bin40(AC)} ({signed40(AC)})")
    print(f"MQ  -> {bin40(0)} (0)")
    print(f"PC  -> {bin20(PC)} ({PC})")

    print("\n--- FINAL RESULT ---")
    print("SUM @ M(36) =", signed40(memory[36]))

if __name__ == "__main__":
    run()
