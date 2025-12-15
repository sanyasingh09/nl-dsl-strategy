# NLP → DSL → Strategy Execution Prototype
## Overview
This project implements an end-to-end system that converts natural language trading instructions into executable strategy logic and runs a simple backtest on time-series market data.

The goal of the project is not to build a production trading engine, but to demonstrate how human-readable rules can be transformed step-by-step into structured logic using a custom DSL, an abstract syntax tree (AST), and generated Python code.

The complete pipeline is:
Natural Language → Structured Rules → DSL → AST → Python Logic → Backtest Execution

## Project Structure
nl_dsl_strategy/
│
├── demo.py
├── nl_parser.py
├── dsl_parser.py
├── ast_nodes.py
├── code_generator.py
├── indicators.py
├── backtest.py
├── data.csv
├── dsl_spec.md
└── README.md

## Natural Language Parsing
The system accepts simple English strategy descriptions such as buying or exiting based on price, volume, or indicators like SMA and RSI.

Instead of using heavy NLP models, the parsing is intentionally lightweight and rule-based. This keeps the logic transparent, easy to debug, and easy to extend. The output of this stage is a structured representation that separates entry and exit rules.

## DSL Design
A small domain-specific language (DSL) is used to represent strategies in a clear and unambiguous way.

The DSL separates entry and exit conditions and supports comparison operators, boolean logic, price fields, volume, and basic indicators. It acts as a clean intermediate layer between natural language and executable Python code.

Example DSL:
ENTRY:
close > sma(close,20) AND volume > 1000000
EXIT:
rsi(close,14) < 30

## Parsing and AST Construction
The DSL text is parsed into an abstract syntax tree (AST). Each rule is represented as structured objects describing fields, indicators, numeric values, and binary operations.

Using an AST makes the strategy logic explicit and allows reliable conversion into executable code without ambiguity.

## Code Generation
The AST is converted into executable pandas expressions. Fields map to dataframe columns, indicators translate into rolling computations, and numeric constants are handled correctly.

The generated expressions evaluate entry and exit conditions row-by-row on the dataset.

## Indicator Computation
The project includes basic implementations of commonly used indicators.

Simple Moving Average (SMA) is calculated using rolling window logic, and Relative Strength Index (RSI) is computed using price differences and rolling averages of gains and losses. These values are added to the dataset before signal evaluation.

## Signal Evaluation
Entry and exit conditions are evaluated as boolean signals for each row in the dataset. These signals indicate when a trade should be entered or exited based on the defined strategy rules.

## Backtest Simulation
A simple backtest engine processes the generated signals.

The simulator starts with no position, enters a trade when an entry signal appears, exits when an exit signal appears, and records trade details such as entry date, exit date, prices, and profit or loss. Only one position is allowed at a time to keep the logic clear and deterministic.

## End-to-End Demo
The `demo.py` script demonstrates the full pipeline by:

- Parsing strategy rules
- Generating DSL and AST
- Converting rules into executable logic
- Evaluating signals on historical data
- Running a backtest and printing results

## Assumptions and Limitations
- The system operates on daily OHLCV data.
- Only one trade can be active at a time.
- The DSL supports a limited but extendable set of indicators and rule patterns.
- The focus is on correctness and clarity rather than performance or production optimization.

## Conclusion
This project demonstrates how natural language instructions can be systematically transformed into executable trading strategies using a well-defined intermediate representation. The modular design makes it easy to extend the system with additional indicators, DSL features, or more advanced backtesting logic.

