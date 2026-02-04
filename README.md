# Binance Futures Testnet Trading Bot (Python)

## Overview
This project is a Python-based CLI trading bot that places MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M).
It was developed as part of a Python Developer internship assignment.

## Features
- MARKET and LIMIT order placement
- BUY and SELL operations
- CLI interface using argparse
- Input validation
- Logging of order activity
- Uses Binance Futures Testnet (no real funds)

## Project Structure
trading-bot/
├── bot/
├── logs/
├── requirements.txt
└── README.md

## Requirements
- Python 3.8+
- python-binance

## Installation
pip install -r requirements.txt

## Usage

Market Order:
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

Limit Order:
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 30000

## Logging
All activity is logged in logs/trading.log

## Author
Snehalatha Mekala
