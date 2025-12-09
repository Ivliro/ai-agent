import os

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(working_directory, file_path))
    if not target.startswith(abs_working_dir):
    # ak je mimo working directory
        return f'Error: Cannot read "{target}" as it is outside the permitted working directory'
    if not os.path.isfile(target):
        return f'Error: File not found or is not a regular file: "{target}"'
    try:
        KONST = 10000
        with open(target,'r') as f:
            file_content_string = f.read(KONST)
            if len(file_content_string) == KONST:
                file_content_string += f'[...File "{target}" truncated at 10000 characters]'
    except Exception as e:
        return f'Error: {e}'
    if 'lorem.txt' in target:
        return len(file_content_string), file_content_string[-111:]
    return file_content_string