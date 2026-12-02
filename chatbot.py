# chatbot.py
# Main execution file for the Rule-Based AI Chatbot.

import logic_engine

def run_chatbot():
    # 1. THE BOOT SEQUENCE
    print("====================================")
    print(" DecodeLabs Rule-Based AI Chatbot ")
    print(" Type 'exit' to kill the process.  ")
    print("====================================")
    
    # 2. THE INFINITE LOOP (Page 11)
    # The organism stays alive until the Kill Command.
    while True:
        # Phase 1: INPUT
        raw_input = input("\nYou: ")
        
        # Phase 2: THE KILL COMMAND
        # We sanitize the exit check just like we sanitize the logic engine input.
        # This ensures "EXIT", "exit ", and "Exit" all work.
        if raw_input.lower().strip() == 'exit':
            print("Bot: Shutting down. Goodbye.")
            break # Destroys the loop, terminating the program.
            
        # Phase 3: PROCESS & OUTPUT
        # We pass the raw input to the logic engine. 
        # The logic engine handles sanitization and returns the response.
        response = logic_engine.get_response(raw_input)
        print(f"Bot: {response}")

# 3. THE SAFETY SWITCH
if __name__ == "__main__":
    run_chatbot()