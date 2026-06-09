import sys

def encode_file_to_variable(file_path):
    """
    Reads a file and returns it as an escaped string 
    wrapped in triple double quotes.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            
        # Escape backslashes first, then escape double quotes
        escaped_content = content.replace('\\', '\\\\').replace('"', '\\"')
        
        # Wrap in triple quotes to easily support multi-line text
        return f'"""\n{escaped_content}"""'
        
    except FileNotFoundError:
        return f"Error: The file '{file_path}' was not found."

def main():
	print(encode_file_to_variable(sys.argv[1]))

if __name__ == "__main__":
	main()

