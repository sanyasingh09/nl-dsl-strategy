from ast_nodes import BinaryOp, Field, Indicator, Number

def parse_expression(expr):
    expr = expr.strip()

    if "sma" in expr:
        inside = expr[expr.find("(") + 1 : expr.find(")")]
        field, period = inside.split(",")
        return Indicator("sma", field.strip(), int(period))

    if "rsi" in expr:
        inside = expr[expr.find("(") + 1 : expr.find(")")]
        field, period = inside.split(",")
        return Indicator("rsi", field.strip(), int(period))

    if expr.replace(".", "").isdigit():
        return Number(float(expr))

    return Field(expr)

def parse_rule(rule):
    for op in [">=", "<=", "==", ">", "<"]:
        if op in rule:
            left, right = rule.split(op)
            return BinaryOp(
                parse_expression(left),
                op,
                parse_expression(right)
            )

    raise ValueError("Invalid rule: " + rule)

def parse_dsl(dsl_text):
    lines = [l.strip() for l in dsl_text.splitlines() if l.strip()]

    ast = {"entry": [], "exit": []}
    mode = None

    for line in lines:
        if line.upper().startswith("ENTRY"):
            mode = "entry"
            continue

        if line.upper().startswith("EXIT"):
            mode = "exit"
            continue

        if "AND" in line:
            parts = line.split("AND")
            for part in parts:
                ast[mode].append(parse_rule(part.strip()))
        else:
            ast[mode].append(parse_rule(line))

    return ast
