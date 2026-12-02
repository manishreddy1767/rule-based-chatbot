# DecodeLabs Project 1: Rule-Based AI Chatbot

## Overview
This repository contains Project 1 of the DecodeLabs Industrial Training Kit (Batch 2026). The goal is to build a deterministic, rule-based chatbot that demonstrates foundational AI concepts: Control Flow, Logic, and the Input-Process-Output (IPO) model.

## Architecture
Instead of a linear `if-elif` ladder (which scales poorly), this project utilizes a dictionary-based hash map for O(1) lookup performance. The code is separated into two modules:
*   `chatbot.py`: Handles the Input/Output loop and Kill Command.
*   `logic_engine.py`: Handles sanitization and deterministic response mapping.

## How to Run
1. Clone the repository.
2. Run `python chatbot.py` in your terminal.
3. Type `exit` to terminate the infinite loop.