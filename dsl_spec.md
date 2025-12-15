# Trading Strategy DSL
## What this DSL is for
This DSL is a small, readable language created to describe simple trading strategies.
It sits between normal English and Python code, making strategies easier to understand,
validate, and execute.

The language focuses on entry and exit rules based on price data, volume, and common
technical indicators.

## Overall Structure
A strategy always contains two sections:

ENTRY:
Defines the conditions under which a trade should be entered.

EXIT:
Defines the conditions under which a trade should be exited.

Both sections are optional, but a complete strategy usually includes both.

## Rule Format
Each rule follows a simple comparison pattern:

left_expression operator right_expression

Multiple rules can be combined using boolean logic.

## Supported Comparison Operators
The DSL supports the following operators:
- >
- <
- >=
- <=
- ==

These operators behave the same way as in standard mathematics and Python.

## Boolean Logic
Rules can be combined using:

- AND
- OR

Parentheses may be used to group conditions and control evaluation order.

## Supported Data Fields
The following fields can be used directly in rules:
- open
- high
- low
- close
- volume

These fields represent daily OHLCV market data.

## Supported Indicators
### Simple Moving Average (SMA)
Syntax:
sma(field, period)

Example:
sma(close, 20)

This represents the moving average of a field over a given number of periods.

### Relative Strength Index (RSI)
Syntax:
rsi(field, period)

Example:
rsi(close, 14)

This represents the RSI value calculated over the specified period.

## Example Strategy
ENTRY:
close > sma(close,20) AND volume > 1000000

EXIT:
rsi(close,14) < 30

## Assumptions and Limitations
- All strategies operate on daily time-series data.
- Only one trade can be active at a time.
- Indicators are calculated using past data only.
- The DSL is intentionally simple and does not aim to cover every possible trading rule.
