# logic_engine.py
# This module handles the deterministic rules and dictionary mapping.

# 1. THE KNOWLEDGE BASE (The Rule Dictionary)
# Instead of a massive if-elif ladder (Page 12), we map inputs directly to outputs.
# This gives us O(1) constant time complexity for lookups.
RULES = {
    "hello": "Hello! I am the DecodeLabs Logic Engine.",
    "hi": "Hi there! How can I help you today?",
    "hey": "Hey! Systems are online and ready.",
    "how are you": "I am a deterministic system. I am always operating at 100% capacity.",
    "what is your purpose": "To demonstrate control flow, decision-making logic, and the IPO model.",
    "who made you": "I was built as part of the DecodeLabs Industrial Training Kit, Batch 2026.",
    "help": "You can say hello, ask how I am, or type 'exit' to terminate the loop."
}

def get_response(raw_input):
    """Returns the mapped response for a given input."""
    
    # 2. PHASE 1: SANITIZATION & NORMALIZATION (Page 10)
    # We never trust raw user input. We standardize it before processing.
    # .lower() makes it case-insensitive. .strip() removes accidental whitespace.
    clean_input = raw_input.lower().strip()
    
    # 3. THE DETERMINISTIC LOOKUP
    # We use .get() instead of direct access (RULES[clean_input]) to prevent crashes.
    # If the key doesn't exist, it safely returns the default fallback message.
    response = RULES.get(clean_input, "I do not understand that command. Type 'help' for options.")
    
    return response