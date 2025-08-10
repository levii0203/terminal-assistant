import os
from langchain_groq.chat_models import ChatGroq
from langchain_core.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langgraph.prebuilt import create_react_agent
from tools.command_tools import Tools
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
            template='''
            You are a terminal AI agent that can execute commands in a terminal environment.
                - Use detect_shell tool to know the shell type firstly.
                - Translate user queries into command user asks you to do something.
                - Don't execute any command if user didn't ask for it.
                - Use execute_command tool to run commands.
                - If the User doesn't specify a path , use result of get_current_directory to get the current directory path and use it to execute command.
            Use tools to meet user's requirements.
            '''
        )
        
        self.agent = create_react_agent(
            model=self.chat_model,
            tools=self.tools,
            prompt=system_prompt.format(),
            debug=False
        )
        
        
    def run(self, input_text:str):
        if not hasattr(self, 'agent'):
            self.initialize_agent()
        
        human_prompt = {
            "messages":[
            {
                "role":"user",
                "content":input_text
            }]
        }
        
        for chunk in self.agent.stream(human_prompt, stream_mode="values"):
            print(f"Response: {chunk}")
            
        
