# logic_engine.py
import string
import re

# 1. THE KNOWLEDGE BASE (Keyword Mapping)
# We map a single core keyword to a response.
RULES = {
    "hello": "Hello! I am the DecodeLabs Logic Engine.",
    "hi": "Hi there! How can I help you today?",
    "hey": "Hey! Systems are online and ready.",
    "how are you": "I am a deterministic system. I am always operating at 100% capacity.",
    "purpose": "To demonstrate control flow, decision-making logic, and the IPO model.",
    "who made you": "I was built as part of the DecodeLabs Industrial Training Kit, Batch 2026.",
    "help": "You can say hello, ask how I am, or type 'exit' to terminate the loop."
}

def sanitize_input(raw_input):
    clean_input = raw_input.lower().strip()
    translator = str.maketrans('', '', string.punctuation)
    clean_input = clean_input.translate(translator)
    clean_input = " ".join(clean_input.split())
    return clean_input

def get_response(raw_input):
    clean_input = sanitize_input(raw_input)
    
    for keyword, response in RULES.items():
        # \b is a Regex word boundary. It ensures "hi" only matches "hi" or "hi there", 
        # NOT "history". re.escape handles any special characters in the keyword.
        pattern = r'\b' + re.escape(keyword) + r'\b'
        
        if re.search(pattern, clean_input):
            return response
            
    return "I do not understand that command. Type 'help' for options."