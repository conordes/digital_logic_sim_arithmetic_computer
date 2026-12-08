import ast
import re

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
}

AST_OP_MAP = {
    ast.Add: "add",
    ast.Sub: "sub",
    ast.Mult: "mul",
    ast.LShift: "lshift",
    ast.RShift: "rshift",
    ast.BitXor: "xor",
    ast.BitOr: "or",
    ast.BitAnd: "and",
}

def normalize_equation(expr: str) -> str:
    # Convert human words to Python bitwise/math operators for AST parsing
    expr = re.sub(r"\bleft\s+shi[f]?t\b", "<<", expr, flags=re.IGNORECASE)
    expr = re.sub(r"\bright\s+shi[f]?t\b", ">>", expr, flags=re.IGNORECASE)
    expr = re.sub(r"\bxor\b", "^", expr, flags=re.IGNORECASE)
    expr = re.sub(r"\band\b", "&", expr, flags=re.IGNORECASE)
    expr = re.sub(r"\bor\b", "|", expr, flags=re.IGNORECASE)
    return expr

class EquationCompiler:
    def __init__(self):
        self.instructions = []  # List of (mnemonic, mj, mi, ms, description)
        self.next_reg = 1       # r0 is reserved for final output; temps start at r1

    def alloc_reg(self) -> int:
        reg = self.next_reg
        if reg > 15:
            raise ValueError("Expression too deep: ran out of 4-bit RAM registers (r1-r15).")
        self.next_reg += 1
        return reg

    def emit_load(self, val: int, reg: int):
        if not 0 <= val <= 127:
            raise ValueError(f"Immediate literal {val} must be between 0 and 127.")
        # Op=31 (load), MJ=val, MI=0, MS=reg
        self.instructions.append(("load", val, 0, reg, f"load #{val} r{reg}"))

    def emit_alu(self, mnemonic: str, left_reg: int, right_reg: int, dest_reg: int):
        # Direct register reads set bit 7 (128 | reg); destination MS is raw reg
        mj = 128 | left_reg
        mi = 128 | right_reg
        ms = dest_reg
        self.instructions.append((mnemonic, mj, mi, ms, f"{mnemonic} r{left_reg} r{right_reg} r{dest_reg}"))

    def compile_node(self, node, target_reg: int = None) -> int:
        if isinstance(node, ast.Constant) and isinstance(node.value, int):
            reg = target_reg if target_reg is not None else self.alloc_reg()
            self.emit_load(node.value, reg)
            return reg

        if isinstance(node, ast.BinOp):
            op_type = type(node.op)
            if op_type not in AST_OP_MAP:
                raise ValueError(f"Unsupported operator: {op_type.__name__}")

            mnemonic = AST_OP_MAP[op_type]
            saved_next_reg = self.next_reg

            left_reg = self.compile_node(node.left)
            right_reg = self.compile_node(node.right)

            # Free temporary registers used by sub-expressions
            self.next_reg = saved_next_reg

            dest_reg = target_reg if target_reg is not None else self.alloc_reg()
            self.emit_alu(mnemonic, left_reg, right_reg, dest_reg)
            return dest_reg

        raise ValueError(f"Unsupported syntax in equation: {ast.dump(node)}")

def compile_equation(raw_eq: str):
    cleaned = normalize_equation(raw_eq)
    tree = ast.parse(cleaned, mode="eval")
    compiler = EquationCompiler()
    # Force the root of the equation to store its final result in r0
    compiler.compile_node(tree.body, target_reg=0)

    top_rom = []
    bottom_rom = []
    asm_lines = []

    for mnemonic, mj, mi, ms, desc in compiler.instructions:
        op = OPCODES[mnemonic]
        top_rom.append((op << 8) | mj)
        bottom_rom.append((mi << 8) | ms)
        asm_lines.append(desc)

    return asm_lines, top_rom, bottom_rom

if __name__ == "__main__":
    eq = input("Enter equation (e.g., (5+7)+(8*11)+(10 left shift 1)): ").strip()
    asm, top, bottom = compile_equation(eq)

    print("\n=== Generated Assembly ===")
    for i, line in enumerate(asm):
        print(f"Row {i}: {line}")

    print("\n=== Top ROM Numbers ===")
    for n in top:
        print(n)

    print("\n=== Bottom ROM Numbers ===")
    for n in bottom:
        print(n)