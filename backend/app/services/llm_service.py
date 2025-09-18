# app/services/llm_service.py
import os
import json
import aiohttp
from typing import Dict, Any, List, Optional

class LLMService:
    """Service for interacting with LLM APIs"""
    
    def __init__(self):
        # Load API key from environment variable
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        
        # Default to OpenAI API
        self.api_url = "https://api.openai.com/v1/chat/completions"
        self.model = "gpt-4"  # Can be configured as needed
    
    async def get_response(self, prompt: str) -> str:
        """Get a response from the LLM API"""
        
        # Check if API key is available
        if not self.api_key:
            # Return a mock response for development if no API key
            return self._get_mock_response(prompt)
        
        # Prepare request
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        
        data = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": prompt},
                {"role": "user", "content": "Please respond based on the given context."}
            ],
            "max_tokens": 1000,
            "temperature": 0.7
        }
        
        # Make API request
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(self.api_url, 
                                     headers=headers, json=data) as response:
                    if response.status == 200:
                        result = await response.json()
                        return result["choices"][0]["message"]["content"]
                    else:
                        # Log error and fall back to mock response
                        error_text = await response.text()
                        print(f"LLM API Error: {response.status} - {error_text}")
                        return self._get_mock_response(prompt)
        except Exception as e:
            # Log error and fall back to mock response
            print(f"LLM API Exception: {str(e)}")
            return self._get_mock_response(prompt)
    
    def _get_mock_response(self, prompt: str) -> str:
        """Generate a mock response when API is unavailable (for development)"""
        
        # Extract any mentions of virtues and literary works for contextualizing the mock response
        prompt_lower = prompt.lower()
        
        # Check if this is about generating questions
        if "generate" in prompt_lower and "question" in prompt_lower:
            return json.dumps([
                "What does this virtue look like in practice according to the literary work?",
                "How does the author contrast this virtue with its opposing vices?",
                "What challenges to practicing this virtue are illustrated in the story?",
                "How does this literary approach deepen your understanding compared to abstract definitions?",
                "How might you apply insights from this work to develop this virtue in your own life?"
            ])
        
        # Basic mock response
        return "This is a placeholder response. To get proper LLM-generated responses, please configure the API key in the environment variables."

# Create a singleton instance
llm_service = LLMService()