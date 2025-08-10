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
    try:
        chunks = command.split(" ")
        res = subprocess.run(chunks, capture_output=True, check=True, shell=True, text=True)
        print(f"#########\n\n{res.stdout}\n\n##############")
        return f"Output: {res.stdout}"
    except Exception as e:
        return f"Error executing command: {str(e)}"
    
    
Tools = [get_current_directory,detect_shell,execute_command]
