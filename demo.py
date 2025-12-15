import pandas as pd
from dsl_parser import parse_dsl
from code_generator import generate_code
from indicators import compute_rsi
from backtest import run_backtest

df = pd.read_csv("data.csv")
df["date"] = pd.to_datetime(df["date"])

df["rsi_14"] = compute_rsi(df, 14)

dsl = """
ENTRY:
close > sma(close,20) AND volume > 1000000
EXIT:
rsi(close,14) < 30
"""

ast = parse_dsl(dsl)
entry_code, exit_code = generate_code(ast)

df["entry_signal"] = eval(entry_code)
df["exit_signal"] = eval(exit_code)

result = run_backtest(df)

print("Total PnL:", result["total_pnl"])
print("Number of trades:", result["num_trades"])
print("Trades:")
for t in result["trades"]:
    print(t)
