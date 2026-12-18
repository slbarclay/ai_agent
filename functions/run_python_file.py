import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a python script",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Name of Python file to run",
                },
                "args": {
                    "type": "array",
                    "description": "Optional arguments to pass to the file call",
                    "items": {
                        "type": "string"
                    }
                },
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        result_string: str = ""

        if os.path.commonpath([abs_path,target_file]) == abs_path:

            if os.path.isfile(target_file):
                if target_file.endswith(".py"):
                    command = ["python", target_file]

                    if args != None:
                        command.extend(args)

                    result = subprocess.run(command, capture_output=True, cwd=abs_path, timeout=30, text=True)

                    if result.returncode != 0:
                        result_string += f"Process exited with code {result.returncode}\n"

                    if result.stdout == "" and result.stderr == "":
                        result_string += "No output produced\n"
                    else:
                        result_string += f"STDOUT: {result.stdout}\n"
                        result_string += f"STDERR: {result.stderr}\n"

                    return result_string
                else:
                    return f'Error: "{file_path}" is not a Python file'
            else:
                return f'Error: "{file_path}" does not exist or is not a regular file'

        else:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    except Exception as e:
        return f'Error: executing Python file: {e}'
