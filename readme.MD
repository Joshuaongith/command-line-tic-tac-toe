# Terminal Tic Tac Toe

A lightweight, fully featured text-based Tic Tac Toe game written in Python. This project demonstrates foundational software engineering principles, including recursive algorithms, fault-tolerant file I/O, and clean terminal UI design.

## Core Features

* **Three-Tier AI Opponent:** Includes an 'Unbeatable' mode powered by the Minimax algorithm, mathematically ensuring the computer never loses.
* **Persistent State Management:** Implements a 'Read and Rotate' pattern via a dynamically generated JSON file to remember which player starts the next game, even if execution is abruptly halted.
* **Zero Dependencies:** Built entirely with Python's standard library, utilizing `math`, `random`, `time`, and `json`.
* **ANSI UI Highlighting:** Employs terminal escape codes to vividly highlight winning alignments without bloating the interface or requiring heavy graphical libraries.

## Installation and Execution

This script requires Python 3.x and runs natively in standard terminal environments.

1. Clone the repository to your local machine.
2. Navigate into the project directory.
3. Execute the script using `python main.py` (or `python3 main.py` depending on your environment).

## Technical Architecture

* **EAFP File Handling:** Adheres to the 'Easier to Ask for Forgiveness than Permission' paradigm for file reading, safely bypassing Time-of-Check to Time-of-Use (TOCTOU) race conditions.
* **Memory Efficiency:** Manages the game state through a lightweight, zero-indexed 1D list mapped cleanly to 1–9 user inputs.
* **Author:** Joshua Uzochukwu
