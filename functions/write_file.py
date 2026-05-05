import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file relative to the working directory. If the file does not exist, it will be created. If it does exist, it will be overwritten.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write content to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    abs_working_directory = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_working_directory, file_path))
    valid_target_dir = os.path.commonpath([abs_working_directory, target_dir]) == abs_working_directory
    absolute_file_path = os.path.join(working_directory, file_path)
    
    try:
       
        if valid_target_dir == False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(absolute_file_path) == True:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        # Check if the file exists
        #if not os.path.isfile(absolute_file_path):
        #    return f'Error: File not found or is not a regular file: "{file_path}"'


        os.makedirs(os.path.dirname(absolute_file_path), exist_ok=True)
        
        full_path = target_dir
        with open(full_path, "w") as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e:
        return f"Error: {e}"
    