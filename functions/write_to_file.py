import os
from google.genai import types


def write_file(working_directory, file_path, content):
    abs_path_work_dir = os.path.abspath(working_directory)
    print(abs_path_work_dir)
    target_dir = os.path.normpath(os.path.join(abs_path_work_dir, file_path))
    print(target_dir)
    valid_dict = os.path.commonpath([abs_path_work_dir, target_dir]) == abs_path_work_dir

    if not valid_dict:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(target_dir):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    os.makedirs(os.path.dirname(target_dir), exist_ok=True)

    with open(target_dir, "w") as f:
        f.write(content)
    
    return f'Succesfuly wrote to "{file_path}" ({len(content)} characters written)'


schema_write_to_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites or creates a file with user provided content.",
    parameters=types.Schema(
        required=["file_path", "content"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to run, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content provided to write to file.",
            ),
        },
    ),
)