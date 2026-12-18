import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes user provided content to a file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The target file user wants written",
                },
                "content": {
                    "type": "string",
                    "description": "Content to be written",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))

        #print(os.makedirs(file_path,exist_ok=True))

        if os.path.commonpath([abs_path,target_file]) == abs_path:

            if os.path.isdir(target_file):
                return f'Error: Cannot write to "{file_path}" as it is a directory'

            os.makedirs(os.path.dirname(target_file),exist_ok=True)

            with open(target_file,"w") as f:
                f.write(content)

            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        else:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    except Exception as e:
        return f'Error: {e}'
