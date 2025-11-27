import os
from langchain_core.tools import tool

@tool
def create_file(file_path: str, content: str):
    """
    Creates a new file at the specified path with the given content.
    Automatically creates directories if they don't exist.
    
    Args:
        file_path (str): The path/name of the file (e.g., 'SnakeGame/main.py').
        content (str): The code or text to write into the file.
        
    Returns:
        str: Success or error message.
    """
    try:
        # 1. Extract directory path from the file path
        directory = os.path.dirname(file_path)
        
        # 2. If a directory path exists and it's not empty, create it
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
            print(f"📂 Created folder: {directory}")

        # 3. Write the file
        with open(file_path, "w", encoding='utf-8') as f:
            f.write(content)
            
        return f"Success: File '{file_path}' created successfully."
        
    except Exception as e:
        return f"Error: Failed to create file '{file_path}'. Reason: {str(e)}"

# Export the tool
tools_list = [create_file]