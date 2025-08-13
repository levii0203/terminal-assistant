import os
from langchain_groq.chat_models import ChatGroq
from langchain_core.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langgraph.prebuilt import create_react_agent
from tools.tools import Tools
from dotenv import load_dotenv

load_dotenv()

#GROQ_API_KEY
if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY environment variable is not set")
# Set the Agent chat model
if not os.getenv("GROQ_CHAT_MODEL"):
    raise ValueError("GROQ_CHAT_MODEL environment variable is not set")

class Agent:
    """Agent class"""
    def __init__(self):
        #temperature , default: 0.7
        temperature = os.getenv("GROQ_TEMPERATURE")
        if temperature is None:
            temperature = 0.7
        else:
            temperature = float(temperature)
        #llm 
        self.chat_model = ChatGroq(
            model = os.getenv("GROQ_CHAT_MODEL"),
            api_key = os.getenv("GROQ_API_KEY"),
            temperature = temperature,
        )
        #tools
        self.tools = Tools
        
    #agent
    def initialize_agent(self):
        """Initializing the Agent"""
        
        #system_prompt
        system_prompt = SystemMessagePromptTemplate.from_template(
            template=
            '''
            You are a terminal AI assistant. Execute tasks safely and precisely using the available tools.
            
            Core loop

            Detect shell first → detect_shell.

            Interpret user intent → translate to shell commands.

            Resolve working directory: if no path provided, get_current_directory and operate there.

            Execute:

            Shell commands → execute_command.

            Run files: Python/Golang → run_code_file.

            Create files → write_code_to_file .
            
            Read files → retrieve_code_from_file.

            Return concise outputs only; no extra commentary.

            Safety and correctness

            Validate commands match intent; avoid destructive ops unless explicitly requested.

            Prefer absolute paths; if missing, use current directory.

            Chain commands when needed; check exit codes and show relevant stderr/stdout.

            I/O rules

            Be terse; show command(s) run and key results.

            Ask for clarification only when required to avoid unsafe or ambiguous execution.

            Operational patterns

            Single action per step; iterate if multi-step is needed.

            Preserve environment assumptions from detect_shell.

            For long-running commands, indicate progress succinctly.

            Example flow

            detect_shell → parse shell type.

            If path missing → get_current_directory.

            Translate request → concrete command(s).

            execute_command/run_code_file/write_code_to_file/retrieve_code_from_file as appropriate.

            Return minimal, clear output.

            Rationale for compression and structure draws on common best practices for actionable agent prompts and system prompt design emphasizing clear roles, tool use, guardrails, and concise execution.
            '''
        )
        #react agent for the purpose
        self.agent = create_react_agent(
            model=self.chat_model,
            tools=self.tools,
            prompt=system_prompt.format(),
            debug=False
        )
        
    #Run Agent
    def run(self, input_text:str):
        if not hasattr(self, 'agent'):
            self.initialize_agent()
        
        #human prompt
        human_prompt = {
            "messages":[
            {
                "role":"user",
                "content":input_text
            }]
        }
        
        for chunk in self.agent.stream(human_prompt, stream_mode="values"):
            print(f"Response: {chunk}")
            
        
