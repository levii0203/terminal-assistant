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
def write_code_to_file(filepath:str, code:str) -> str:
    """Writing code to a file"""
    
    "Args:"
    "       filepath(str): the path of the file"
    "       code(str): The code to be written in the file"
    "Returns:"
    "       [str]: the output of the tool execution"
    ###################################################
    if not os.path.exists(filepath):
        return f"Error: the file doesn't exist or wrong path"
    try:
        with open(filepath,"w", encoding="utf-8") as file:
            file.write(code)
        return "The code written successfully"
    except Exception as e:
        return f"Error while executing tool: {str(e)}"
    
Command_tools = [get_current_directory,detect_shell,execute_command, run_code_file,write_code_to_file]
