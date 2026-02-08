import os
from google.genai import types

def get_file_content(working_directory, file_path):
    abs_path_working_directory = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_path_working_directory, file_path))
    print(target_dir)
    valid_target_dir = os.path.commonpath([abs_path_working_directory, target_dir]) == abs_path_working_directory

    if not valid_target_dir:
        return f'Error: Canot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_dir):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    MAX_CHARS = 10000
    with open(target_dir, "r") as f:
        file_content_string = f.read(MAX_CHARS)

    return file_content_string

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves content of a file if within the working directory, up to a max character count.",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
    ),
)

