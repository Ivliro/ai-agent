import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(working_directory, file_path))
    if not target.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(target):
        return f'File "{file_path}" not found'
    if not target.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        commands = ['python3', target]
        completed = subprocess.run(commands + args, 
                            capture_output=True,
                            text=True, 
                            timeout=30,
                            cwd=abs_working_dir,)
    except Exception as e:
        return f'Error: executing Python file: {e}'
    final = f'STDOUT: {completed.stdout}\nSTDERR: {completed.stderr}'
    if completed.returncode != 0:
        return f'{final}\nError: Process exited with code {completed.returncode}'
    elif completed.stdout == '' and completed.stderr == '':
        return f'No output produced'
    else:
        return final

# print(run_python_file('calculator','main.py'))