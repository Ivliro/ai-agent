import os

def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(working_directory, file_path))
    if not target.startswith(abs_working_dir):
        return f'Error: Cannot write to "{target}" as it is outside the permitted working directory'
    try:
        with open(target, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{target}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'