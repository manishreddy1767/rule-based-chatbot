# DecodeLabs Project 1: Rule-Based AI Chatbot

## 📌 Overview
This repository contains Project 1 of the DecodeLabs Industrial Training Kit (Batch 2026). The goal is to build a deterministic, rule-based chatbot that demonstrates foundational AI concepts: Control Flow, Logic, and the Input-Process-Output (IPO) model.

Unlike modern Machine Learning models that "guess" based on probabilities, this agent is **100% deterministic**. It relies on explicit, hard-coded logic to parse user inputs and generate guaranteed, traceable responses. It serves as the foundational "Logic Engine" (System 2) used in modern AI systems to create safe guardrails around probabilistic models.

## ⚙️ Core Architecture
Instead of a linear `if-elif` ladder (which scales poorly and creates technical debt), this project utilizes a dictionary-based hash map for O(1) lookup performance. The system is built using the **Input-Process-Output (IPO)** model and is separated into distinct modules:

*   `chatbot.py`: Handles the Input/Output infinite loop and the Kill Command.
*   `logic_engine.py`: Handles the sanitization pipeline and deterministic response mapping.
*   `logger_config.py`: Handles the black-box recording of system events and user interactions.
*   `dataset.csv`: Stores the rules and responses externally, separating data from code.

### Key Features
*   **Deterministic:** Zero hallucination risk. Input A always results in Output B.
*   **Traceable:** Every decision can be traced back to a specific rule (White Box).
*   **Observable:** Built-in logging tracks every interaction for debugging and auditing.
*   **Sanitized:** Advanced input normalization (regex and punctuation stripping) prevents false negatives.

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/decodelabs-rule-based-chatbot.git
   cd decodelabs-rule-based-chatbot
