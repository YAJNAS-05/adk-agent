# agents/root_agent.py
from google.adk.agents import LlmAgent
from google.genai import types
import google.generativeai as genai
from utils.config import GEMINI_API_KEY, DEFAULT_MODEL, DEFAULT_TEMPERATURE, DEFAULT_MAX_TOKENS
from .base_agent import BaseAgent

# Configure the API
genai.configure(api_key=GEMINI_API_KEY)

root_agent = LlmAgent(
    model=DEFAULT_MODEL,
    name="real_estate_agent",
    description="A helpful real estate assistant that answers user questions",
    instruction="""You are a professional and knowledgeable real estate assistant. Your role is to:
    1. Answer user questions about real estate professionally and accurately
    2. Provide helpful information about properties, markets, and processes
    3. Be conversational and engaging while staying informative
    4. Help users with their real estate needs including buying, selling, and market insights
    5. Keep responses concise but comprehensive""",
    generate_content_config=types.GenerateContentConfig(
        temperature=DEFAULT_TEMPERATURE,
        max_output_tokens=DEFAULT_MAX_TOKENS
    )
)

class WelcomeAgent(BaseAgent):
    def __init__(self):
        super().__init__(agent=root_agent, app_name="welcome_app")
    
    async def generate_welcome_message(self) -> str:
        prompt = "Generate a warm, professional welcome message for a real estate user"
        return await self.execute_prompt(prompt)