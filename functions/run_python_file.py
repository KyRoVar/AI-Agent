import os
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a specified Python file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to pass to the Python file",
                    items=types.Schema(
                        type=types.Type.STRING,
                        description="Argument value",
                    ),
            ),
        },
    ),
)
def run_python_file(working_directory, file_path, args=None):
    abs_working_directory = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_working_directory, file_path))
    valid_target_dir = os.path.commonpath([abs_working_directory, target_dir]) == abs_working_directory
    if valid_target_dir == False:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if os.path.isfile(target_dir) == False:
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if file_path.endswith(".py") == False:
        return f'Error: "{file_path}" is not a Python file'
    
    try:
        import subprocess
        command = ["python", target_dir]
        if args:
            command.extend(args)
        result = subprocess.run(command, capture_output=True, text=True, cwd=abs_working_directory, timeout=30)
        output = ""
        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}"
        if result.stdout == "" and result.stderr == "":
            output += "No output produced"
        else:
            if result.stdout:
                output += f"STDOUT: \n{result.stdout}"
            if result.stderr:
                if output:
                    output += "\n"
                output += f"STDERR: \n{result.stderr}"
        return output
        
    except Exception as e:
        return f"Error: executing Python file: {e}"