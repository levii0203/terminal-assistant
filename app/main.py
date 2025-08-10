import os
import logging 
from agent import Agent

#logger 
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

#Get current directory 
def get_app_path():
    return os.getcwd()

#app 
def main():
    agent = Agent()
    agent.initialize_agent()
    
    while True:
        user_input = input(f"Terminal AI {get_app_path()} >>")
        if user_input.lower() in ["exit", "quit"]:
            logger.info("Exiting Terminal AI")
            return
        
        try:
            agent.run(user_input)
        except Exception as e:
            logger.error(f"Error: {str(e)}")
        

if __name__ == "__main__":
    main()