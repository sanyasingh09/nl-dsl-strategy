from ast_nodes import Field, Indicator, BinaryOp, Number

def generate_expression(node):
    if isinstance(node, Field):
        return f"df['{node.name}']"

    if isinstance(node, Number):
        return str(node.value)

    if isinstance(node, Indicator):
        if node.name == "sma":
            return f"df['{node.field}'].rolling({node.period}).mean()"
        if node.name == "rsi":
            return f"df['rsi_{node.period}']"

    if isinstance(node, BinaryOp):
        left = generate_expression(node.left)
        right = generate_expression(node.right)
        return f"({left} {node.operator} {right})"

def generate_code(ast):
    entry_parts = [generate_expression(n) for n in ast["entry"]]
    exit_parts = [generate_expression(n) for n in ast["exit"]]

    entry_code = " & ".join(entry_parts)
    exit_code = " & ".join(exit_parts)

    return entry_code, exit_code
