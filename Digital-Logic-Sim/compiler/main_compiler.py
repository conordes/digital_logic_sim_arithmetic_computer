OPCODES = {
    "xor": 0,
    "or": 1,
    "and": 2,
    "not": 3,
    "alltrue": 4,
    "anytrue": 5,
    "lshift": 6,
    "rshift": 7,
    "mul": 8,
    "add": 9,
    "cmp": 10,
    "sub": 25,
    "load": 31,
    "write": 31,
}


def parse_byte(token: str) -> int:
    token = token.strip()
    if len(token) == 8 and set(token) <= {"0", "1"}:
        return int(token, 2)
    val = int(token, 0)
    if not 0 <= val <= 255:
        raise ValueError(f"Byte value {val} must be between 0 and 255.")
    return val


def parse_operand(token: str, is_destination: bool = False) -> int:
    token = token.strip().lower()
    if token.startswith("#"):
        val = int(token[1:])
        if not 0 <= val <= 127:
            raise ValueError(f"Immediate value {val} must be between 0 and 127.")
        return val  # 0xxx xxxx (Immediate)
    if token.startswith("r"):
        reg = int(token[1:])
        if not 0 <= reg <= 15:
            raise ValueError(f"Register r{reg} must be between r0 and r15.")
        # MS destination uses raw register address; MJ/MI direct reads set bit 7 (1xxx xxxx)
        return reg if is_destination else (128 | reg)
    return parse_byte(token)


def assemble_line(line: str) -> tuple[int, int]:
    parts = line.replace(",", " ").split()
    if not parts:
        raise ValueError("Empty line")

    first = parts[0].lower()

    # Option 1: Full 4-part assembly mnemonic (e.g., "load #5 0 r1" or "add r1 r2 r0")
    if first in OPCODES:
        if len(parts) != 4:
            raise ValueError(
                "All 4 fields are required: '<op> <addr1> <addr2> <addr3>' "
                "(use 0 or 00000000 for unused addresses, e.g., 'load #5 0 r1')."
            )
        op = OPCODES[first]
        mj = parse_operand(parts[1], is_destination=False)
        mi = parse_operand(parts[2], is_destination=False)
        ms = parse_operand(parts[3], is_destination=True)

    # Option 2: Raw 4-byte machine code in binary or decimal (e.g., "00011111 00000101 00000000 00000001")
    elif len(parts) == 4:
        op, mj, mi, ms = (parse_byte(p) for p in parts)

    # Option 3: Continuous 32-bit binary string
    elif len(parts) == 1 and len(first) == 32 and set(first) <= {"0", "1"}:
        op = int(first[0:8], 2)
        mj = int(first[8:16], 2)
        mi = int(first[16:24], 2)
        ms = int(first[24:32], 2)

    else:
        raise ValueError(
            f"Unrecognized instruction '{parts[0]}'. "
            f"Enter 4 fields: '<op> <addr1> <addr2> <addr3>' or 4 binary/decimal bytes."
        )

    top_rom = (op << 8) | mj
    bottom_rom = (mi << 8) | ms
    return top_rom, bottom_rom


def main():
    print("Enter 4-field machine code one row at a time:")
    print("  Mnemonic: load #5 0 r1   |   add r1 r2 r0")
    print("  Binary:   00011111 00000101 00000000 00000001")
    print("Type 'done' when finished:\n")

    top_numbers = []
    bottom_numbers = []

    while True:
        try:
            line = input(f"Row {len(top_numbers)}: ").strip()
        except EOFError:
            break

        if not line:
            continue
        if line.lower() in ("done", "exit", "quit", "run"):
            break

        try:
            top, bot = assemble_line(line)
            top_numbers.append(top)
            bottom_numbers.append(bot)
        except ValueError as e:
            print(f"  Error: {e}")

    print("\n=== Top ROM Numbers ===")
    for num in top_numbers:
        print(num)

    print("\n=== Bottom ROM Numbers ===")
    for num in bottom_numbers:
        print(num)


if __name__ == "__main__":
    main()