import os
from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads and returns contents from a given file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path":{
                    "type": "string",
                    "description": "The target file user wants read",
                },
            },
            "required": ["file_path"],
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:

    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        file_content: str = ""


        if os.path.commonpath([abs_path,target_file]) == abs_path:
            if os.path.isfile(target_file):

                with open(target_file,"r") as f:
                    file_content = f.read(MAX_CHARS)

                    if f.read(1):
                        file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

                return file_content

            else:
                return f'Error: File not found or is not a regular file: "{file_path}"'
        else:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    except Exception as e:
        return f'Error: {e}'
