import os
from google.genai import types

def get_files_info(working_directory, directory='.'):
    abs_path_working_dir = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_path_working_dir, directory))
    valid_target_dir = os.path.commonpath([abs_path_working_dir, target_dir]) == abs_path_working_dir

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    
    response_list = []
    dir_contents_list = os.listdir(target_dir)
    for obj in dir_contents_list:
        obj_path = f"{target_dir}/{obj}"
        response_list.append(f"- {obj}: file_size={os.path.getsize(obj_path)} bytes, is_dir={os.path.isdir(obj_path)}")

    return "\n".join(response_list)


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

