import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:

    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        files: list[str] = []


        if os.path.commonpath([abs_path,target_dir]) == abs_path:
            if os.path.isdir(target_dir):
                for file in os.listdir(target_dir):
                    files.append(f'  - {file}: file_size={os.path.getsize(os.path.join(target_dir,file))} bytes, is_dir={os.path.isdir(os.path.join(target_dir,file))}')
                    #return f'Success: "{directory}" is within the working directory'
                    #return f"Error: File '{f}' was not found"
            else:
                return f'    Error: "{directory}" is not a directory'
        else:
            return f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'

        return '\n'.join(files)

    except Exception as e:
        return f'Error: {e}'
