import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    abs_work_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_work_path, file_path))
    is_valid_dir = os.path.commonpath([abs_work_path, target_dir]) == abs_work_path


    if not is_valid_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_dir):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'
    try:
        command = ["python", target_dir]
        if args:
            command.extend(args)
        completed_obj = subprocess.run(command, text=True, timeout=30, capture_output=True, cwd=abs_work_path)
        if completed_obj.returncode != 0:
            return f'Process exited with code {completed_obj.returncode}'
        if not completed_obj.stderr and not completed_obj.stdout:
            return "No output produced"
        print(completed_obj.returncode)
        return f'STDOUT: {completed_obj.stdout}\nSTDERR: {completed_obj.stderr}'
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_py_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file and returns its stderr and stdout if executed.",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="A list of arguments to pass to the python file.",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Individual argument string",
                ),
            ),
        },
    ),
)
