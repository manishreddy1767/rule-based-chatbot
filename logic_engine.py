# logic_engine.py
# This module handles the deterministic rules, sanitization, and dictionary mapping.

import string

# 1. THE KNOWLEDGE BASE (The Rule Dictionary)
RULES = {
    "hello": "Hello! I am the DecodeLabs Logic Engine.",
    "hi": "Hi there! How can I help you today?",
    "hey": "Hey! Systems are online and ready.",
    "how are you": "I am a deterministic system. I am always operating at 100% capacity.",
    "what is your purpose": "To demonstrate control flow, decision-making logic, and the IPO model.",
    "who made you": "I was built as part of the DecodeLabs Industrial Training Kit, Batch 2026.",
    "help": "You can say hello, ask how I am, or type 'exit' to terminate the loop."
}

def sanitize_input(raw_input):
    """
    Advanced Sanitization Pipeline:
    1. Lowercase everything.
    2. Strip leading/trailing whitespace.
    3. Remove ALL punctuation using translation tables.
    """
    # Step 1 & 2: Lowercase and strip edges
    clean_input = raw_input.lower().strip()
    
    # Step 3: Create a translation table that maps every punctuation character to None
    # str.maketrans creates a dictionary mapping ord(char) -> None
    translator = str.maketrans('', '', string.punctuation)
    
    # Apply the translation (removes all punctuation)
    clean_input = clean_input.translate(translator)
    
    # Step 4: Remove extra internal whitespace (e.g., "hello    there" -> "hello there")
    # .split() breaks it into words, .join() puts it back with single spaces
    clean_input = " ".join(clean_input.split())
    
    return clean_input

def get_response(raw_input):
    """Returns the mapped response for a given input."""
    
    # 1. SANITIZE
    clean_input = sanitize_input(raw_input)
    
    # 2. LOOKUP
    response = RULES.get(clean_input, "I do not understand that command. Type 'help' for options.")
    
    return response