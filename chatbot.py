# chatbot.py
import logic_engine
from logger_config import setup_logger

def run_chatbot():
    # 1. INITIALIZE THE LOGGER
    logger = setup_logger()
    
    print("====================================")
    print(" DecodeLabs Rule-Based AI Chatbot ")
    print(" Type 'exit' to kill the process.  ")
    print("====================================")
    
    logger.info("SYSTEM START: Chatbot booted up.")
    
    while True:
        raw_input = input("\nYou: ")
        
        # PHASE 1: LOG THE RAW USER INPUT (before sanitization)
        # We log the raw input to see exactly what the user typed, typos and all.
        logger.info(f"USER_INPUT: {raw_input}")
        
        # PHASE 2: KILL COMMAND
        sanitized_for_exit = logic_engine.sanitize_input(raw_input)
        if sanitized_for_exit == 'exit':
            logger.info("SYSTEM EXIT: Kill command received.")
            print("Bot: Shutting down. Goodbye.")
            break 
            
        # PHASE 3: PROCESS
        response = logic_engine.get_response(raw_input)
        
        # PHASE 4: LOG THE BOT'S RESPONSE
        logger.info(f"BOT_RESPONSE: {response}")
        
        # PHASE 5: OUTPUT
        print(f"Bot: {response}")

if __name__ == "__main__":
    run_chatbot()