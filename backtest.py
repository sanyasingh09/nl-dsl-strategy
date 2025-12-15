def run_backtest(df):
    trades = []
    in_position = False
    entry_price = None
    entry_date = None

    for i in range(len(df)):
        row = df.iloc[i]

        if not in_position and row["entry_signal"]:
            in_position = True
            entry_price = row["close"]
            entry_date = row["date"]

        elif in_position and row["exit_signal"]:
            exit_price = row["close"]
            exit_date = row["date"]

            pnl = exit_price - entry_price

            trades.append({
                "entry_date": entry_date,
                "exit_date": exit_date,
                "entry_price": entry_price,
                "exit_price": exit_price,
                "pnl": pnl
            })

            in_position = False

    total_pnl = sum(t["pnl"] for t in trades)
    num_trades = len(trades)

    return {
        "trades": trades,
        "total_pnl": total_pnl,
        "num_trades": num_trades
    }
