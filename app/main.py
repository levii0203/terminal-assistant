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
    #initializing the agent
    agent.initialize_agent()
    #loop
    try:
        while True: 
            try:
                """Input"""
                user_input = input(f"Terminal AI {get_app_path()} >>")
                """If user input is quit or exit , the script must exist"""
                if user_input.lower() in ["exit", "quit"]:
                    logger.info("Exiting Terminal AI")
                    return
                #running the agent
                agent.run(user_input)
            except Exception as e:
                logger.error(f"Error: {str(e)}")
    except KeyboardInterrupt:
        logger.info("\nReceived keyboard interrupt. Exiting Terminal AI...")
        return

if __name__ == "__main__":
    main()