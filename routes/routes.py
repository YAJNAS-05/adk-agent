from fastapi import APIRouter, HTTPException
import logging
from agents.agent import WelcomeAgent

router = APIRouter()

@router.post("/welcome")
async def get_welcome_message(user_info: dict = None):
    """Get a personalized welcome message for the user with market insights."""
    try:
        welcome_agent = WelcomeAgent()
        response = await welcome_agent.generate_welcome_message()
        return {"message": response}
    except Exception as e:
        logging.error(f"Error in welcome message generation: {str(e)}")
        return {
            "message": "Welcome to our Real Estate Service!",
            "error": str(e),
            "market_insights": {},
            "featured_properties": []
        } 