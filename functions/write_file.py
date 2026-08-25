import os
from config import MAX_CHARS

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes text content to a file inside the working directory, creating directories as needed",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Text content to write into the file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.abspath(os.path.join(working_directory, file_path))

    # Check the validity of the target directory
    valid_target_dir = os.path.commonpath([working_dir_abs,file_path_abs]) == working_dir_abs

    # Catch and return any erros.
    try:
        if valid_target_dir == False:
            return (
                f'Error: Cannot write to "{file_path}" as ' +
                'it is outside the permitted working directory'
            )
        elif valid_target_dir == True:
            if os.path.isdir(file_path_abs) == True:
                return f'Error: Cannot write to "{file_path}" as it is a directory'

            else:
                result = -1
                output = ""

                # BUild the directory structure.
                os.makedirs(os.path.dirname(file_path_abs), exist_ok=True)

                # Open and read teh file.
                with open(file_path_abs, "w") as f:
                    result = f.write(content)

                    # After reading the first MAX_CHARS...
                    if result != -1:
                        output += f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

                return output
    except Exception as e:
        return f"Error: {e}"
