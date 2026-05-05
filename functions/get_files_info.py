import os

from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    abs_working_directory = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_working_directory, directory))
    valid_target_dir = os.path.commonpath([abs_working_directory, target_dir]) == abs_working_directory
    
    try:
        if valid_target_dir == False:
            raise LookupError(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        
        if os.path.isdir(target_dir) == False:
            raise LookupError(f'Error: "{directory}" is not a directory')
        
        files_info = []
        for filename in os.listdir(target_dir):
            filepath = os.path.join(target_dir, filename)
            isdir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            files_info.append(
                    f"- {filename}: file_size={file_size} bytes, is_dir={isdir}"
                                  )

        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}"