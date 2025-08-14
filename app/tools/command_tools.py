import psutil
import os
import subprocess
from pydantic import BaseModel, Field
from langchain_core.tools import tool

@tool
def get_current_directory() -> str:
    """Get the current working directory"""
    ########################################
    return os.getcwd()

@tool 
def detect_shell() -> str:
    """Detect the current shell"""
    
    "Returns:"
    "    str: The name of the detected shell"
    ##############################################
    parent = psutil.Process(os.getpid()).parent()
    grand_parent = parent.parent()
    shell_name = grand_parent.name().lower()
    print(f"shell:{shell_name}")
    if "bash" in shell_name:
        return "Bash shell"
    elif "zsh" in shell_name:
        return "Zsh shell"
    elif "fish" in shell_name:
        return "Fish shell"
    elif "powershell" in shell_name or "pwsh" in shell_name:
        return "PowerShell shell"
    elif "cmd" in shell_name:
        return "Command Prompt shell"
    else:
        return "unknown shell"
    
@tool
def execute_command(command:str) -> str:
    """Executing the any command"""
    
    "Args:"
    "       command (str): The command to be executed"
    "Returns:"
    "    [str]: The output of the executed command"
    ################################################
    try:
        chunks = command.split(" ")
        res = subprocess.run(chunks, capture_output=True, check=True, shell=True, text=True)
        print(f"#########\n\n{res.stdout}\n\n##############")
        return f"Output: {res.stdout}"
    except Exception as e:
        return f"Error executing command: {str(e)}"

@tool
def run_code_file(language:str, filepath:str)-> str:
    """Running a file if it's in python, go""" 
    
    "Args:"
    "       language(str): The language of the file"
    "       filepath(str): The path of the file"
    "Returns:"
    "    [str]: The output result of the file"
    ####################################################
    try:
        res = None
        if language=="python" or language=="Python":
            res = subprocess.run(['python',f"{filepath}"],check=True, text=True,shell=True)
        elif language=="go" or language=="Golang" or language=="golang":
            res = subprocess.run(['go',"run",f"{filepath}"],check=True, text=True,shell=True)
        return f"Output: {res.stdout.format()}"
    except Exception as e:
        return f"Error executing the tool: {str(e)}" 
    
@tool 
def write_code_to_file(filepath: str, code: str) -> str:
    """Write code to a specified file.

    Args:
        filepath (str): The path to the file where the code will be written.
        code (str): The code to write to the file.

    Returns:
        str: A message indicating the result of the operation, either success or an error description.
    """
    ##################################################################
    try:
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as file:
            file.write(code)
        return f"Code written successfully to {filepath}"
    except (IOError, OSError) as e:
        return f"Error writing to file {filepath}: {str(e)}"
    except TypeError as e:
        return f"Error: Invalid input type for filepath or code: {str(e)}"
    
Command_tools = [get_current_directory,detect_shell,execute_command, run_code_file,write_code_to_file]
