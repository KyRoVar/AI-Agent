import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the content of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to retrieve content from, relative to the working directory",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    abs_working_directory = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_working_directory, file_path))
    valid_target_dir = os.path.commonpath([abs_working_directory, target_dir]) == abs_working_directory

    try:
        if valid_target_dir == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Construct the absolute path to the file
        absolute_file_path = os.path.join(working_directory, file_path)

        # Check if the file exists
        if not os.path.isfile(absolute_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read and return the content of the file
      
        with open(absolute_file_path, 'r') as file:
            content = file.read(MAX_CHARS)  # Read up to MAX_CHARS characters to prevent memory issues
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            

        return content
    except Exception as e:
        return f"Error: {e}"