# agents/base_agent.py
import uuid
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
import logging

class BaseAgent:
    def __init__(self, agent, app_name="real_estate_app"):
        self.session_service = InMemorySessionService()
        self.runner = Runner(
            agent=agent,
            app_name=app_name,
            session_service=self.session_service
        )
        self.app_name = app_name
    
    async def execute_prompt(self, prompt_text: str) -> str:
        # Generate unique IDs per request
        unique_id = str(uuid.uuid4())
        session_id = f"session_{unique_id}"
        user_id = f"user_{unique_id}"

        try:
            # Create session
            await self.session_service.create_session(
                app_name=self.app_name,
                user_id=user_id,
                session_id=session_id
            )

            # Create content with provided text
            content = types.Content(
                role="user",
                parts=[types.Part(text=prompt_text)]
            )

            final_response = ""

            # Execute the agent
            async for event in self.runner.run_async(
                user_id=user_id,
                session_id=session_id,
                new_message=content
            ):
                if event.is_final_response() and event.content and event.content.parts:
                    final_response = event.content.parts[0].text
                    break

            return final_response

        except Exception as e:
            logging.error(f"Error in agent execution: {str(e)}")
            return "I apologize, but I'm unable to process your request at the moment."

        finally:
            try:
                await self.session_service.delete_session(
                    app_name=self.app_name,
                    user_id=user_id,
                    session_id=session_id
                )
            except Exception as e:
                logging.warning(f"Failed to clean up session: {str(e)}")
        
        
