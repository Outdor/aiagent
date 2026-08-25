import os
from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads a file within the working directory and returns up to MAX_CHARS of its content",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}


def get_file_content(working_directory: str, file_path: str) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.abspath(os.path.join(working_directory, file_path))

    # Check the validity of the target directory
    valid_target_dir = os.path.commonpath([working_dir_abs,file_path_abs]) == working_dir_abs

    # Catch and return any erros.
    try:
        if valid_target_dir == False:
            return (
                f'Error: Cannot read "{file_path}" as ' +
                'it is outside the permitted working directory'
            )
        elif valid_target_dir == True:
            if os.path.isfile(file_path_abs) == False:
                return f'Error: File not found or is not a regular file: "{file_path}"'

            else:
                # BUild a return string.
                result = ""

                # Open and read teh file.
                with open(file_path_abs, "r") as f:
                    result = f.read(MAX_CHARS)

                    # After reading the first MAX_CHARS...
                    if f.read(1):
                        result += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

                return result
    except Exception as e:
        return f"Error: {e}"
