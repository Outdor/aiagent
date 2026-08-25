import os
import subprocess
from config import MAX_CHARS

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file inside the working directory and returns its stdout and stderr",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python file",
                },
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.abspath(os.path.join(working_directory, file_path))

    # Check the validity of the target directory
    valid_target_dir = os.path.commonpath([working_dir_abs,file_path_abs]) == working_dir_abs

    # Catch and return any erros.
    try:
        if valid_target_dir == False:
            return (
                f'Error: Cannot execute "{file_path}" as ' +
                'it is outside the permitted working directory'
            )
        elif valid_target_dir == True:
            if os.path.isfile(file_path_abs) == False:
                return f'Error: "{file_path}" does not exist or is not a regular file'

            if file_path[-3:] != ".py":
                return f'Error: "{file_path}" is not a Python file'

            else:
                result = ""
                command = ["python", file_path_abs]
                if args:
                    command.extend(args)
                output = subprocess.run(
                    command,
                    cwd=working_dir_abs,
                    timeout=30,          # seconds, not ms
                    capture_output=True, # captures stdout/stderr
                    text=True            # decode to string
                )

                if output.returncode == 0:
                    result = f'Process exited with code {output.returncode}\n'
                if output.stdout == "" and output.stderr == "":
                    result += f'No output produced\n'
                else:
                    if output.stdout:
                        result += f'STDOUT: {output.stdout}\n'
                    if output.stderr:
                        result += f'STDERR: {output.stderr}\n'
                return result
    except Exception as e:
        return f"Error: executing Python file: {e}"
