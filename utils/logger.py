import os
from datetime import datetime

class ActivityLogger:
    """A simple logger to write timestamped messages to a file."""
    
    def __init__(self, log_file):
        self.log_file = log_file
        # Create the directory for the log file if it doesn't exist
        log_dir = os.path.dirname(log_file)
        os.makedirs(log_dir, exist_ok=True)

    def log(self, message):
        """Writes a message to the log file with a timestamp."""
        try:
            # Get current timestamp in a clean format
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"[{timestamp}] - {message}\n"
            
            # Open the log file in 'append' mode ('a')
            with open(self.log_file, 'a') as f:
                f.write(log_entry)
        except Exception as e:
            print(f"Error writing to log file: {e}")