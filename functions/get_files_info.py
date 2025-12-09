import os
from pathlib import Path
from google.genai import types
from prompts import system_prompt

def validate_directory(directory, working_directory):
    abs_directory = Path(directory).resolve()
    abs_working_directory = Path(working_directory).resolve()
    
    # Check if abs_directory is relative to working_directory
    try:
        abs_directory.relative_to(abs_working_directory)
    except ValueError:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    return None

def get_files_info(working_directory, directory='.'):
    abs_working_dir = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(working_directory, directory))
    if not target.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    # validate_directory(working_directory,directory)
    if os.path.isdir(target) == False:
        return f'Error: {target} is not a directory'
    try:
        result = []
        for item in os.listdir(target):
            item_path = os.path.join(target, item)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            result.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")
        return '\n'.join(result)
    except Exception as e:
        print(f'Error: {e}')

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the file contents as a string up to 10000 characters, or an error string if something went wrong.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file we want to return contents of, relative to the working directory. If not provided, throws some errors. Also only can work inside permitted working directory.",
            ),
        },
    ),
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python script, if it is a Python file and prints out standard output it outputs or error if something goes wrong.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the python file we want to run, relative to the working directory. If not provided, throws some errors. ALso if arguments are provided, handles those too.",
            ),
        },
    ),
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file given file_path. If file doesn't exist yet, it creates the file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file we want to write into.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="the content to write into a file",
            ),
        },
    ),
)

available_functions = types.Tool(
    function_declarations=[schema_get_files_info,
                           schema_get_file_content,
                           schema_run_python_file,
                           schema_write_file],
)