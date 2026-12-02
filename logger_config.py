# logger_config.py
import logging
import os

def setup_logger():
    """Configures the system to log to a file and to the console."""
    
    # 1. Create a directory for logs if it doesn't exist
    if not os.path.exists('logs'):
        os.makedirs('logs')
        
    # 2. Get the root logger
    logger = logging.getLogger('ChatbotLogger')
    
    # Set the minimum level to capture (INFO and above). 
    # To see debug messages, change to logging.DEBUG.
    logger.setLevel(logging.INFO)
    
    # 3. Create the formatter (Format: Date Time - Level - Message)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    
    # 4. Create a File Handler (Saves to a file)
    file_handler = logging.FileHandler('logs/chat_history.log')
    file_handler.setFormatter(formatter)
    
    # 5. Create a Console Handler (Prints to the terminal)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    
    # 6. Add handlers to the logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger