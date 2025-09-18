# app/services/prompt_service.py
from typing import Dict, Any, Optional, List

class PromptService:
    """Service for generating prompts for LLM interaction"""
    
    def generate_virtue_chat_prompt(self, virtue: Any, message: str, literary_source: Optional[Dict[str, Any]]) -> str:
        """Generate a dynamic prompt for the LLM based on the virtue ethics context"""
        
        # Base context about virtue ethics and Nussbaum's approach
        base_context = f"""
        You are an AI assistant specializing in virtue ethics through Martha Nussbaum's approach of using literature to develop ethical understanding.
        
        You're discussing the virtue of {virtue.name}, which represents the mean between {virtue.deficiency} (deficiency) and {virtue.excess} (excess).
        
        About this virtue: {virtue.description}
        
        Martha Nussbaum argues that literature is uniquely suited to develop our moral perception and ethical understanding in ways abstract philosophical treatises cannot. Through engaging with complex narratives and characters, we develop a richer, more nuanced understanding of ethical concepts than we could through abstract principles alone.
        """
        
        # Add literary context if available
        literary_context = ""
        if literary_source:
            themes = ", ".join(literary_source.get('themes', []))
            key_passages = ", ".join(literary_source.get('key_passages', []))
            
            literary_context = f"""
            The user wants to explore this virtue through the lens of "{literary_source['work']}" by {literary_source['author']}.
            
            About this work: {literary_source.get('description', '')}
            
            Key themes in this work include: {themes}
            
            Key passages: {key_passages}
            """
        
        # Instructions for response style
        instructions = """
        Your responses should:
        1. Draw specific connections between the literary work and the virtue
        2. Highlight how the literary approach develops ethical understanding
        3. Explain the virtue in terms of Aristotle's mean between deficiency and excess
        4. Relate the literary insights to practical ethical development
        
        Incorporate Nussbaum's perspective on how literature engages our emotions and imagination to develop moral perception. Be conversational but thoughtful in your responses.
        
        Keep your responses focused and concise (under 300 words) while still being insightful.
        """
        
        # Combine all parts with the user's question
        full_prompt = f"{base_context}\n\n{literary_context}\n\n{instructions}\n\nUser's question: {message}\n\nYour response:"
        
        return full_prompt
    
    def generate_suggested_questions_prompt(self, virtue: Any, literary_source: Dict[str, Any], context_messages: Optional[List[Dict[str, Any]]] = None) -> str:
        """Generate a prompt for creating suggested questions about a virtue through a literary lens"""
        
        # Base prompt
        prompt = f"""
        Generate 3-4 thoughtful questions a user might want to ask about the virtue of {virtue.name} as explored through "{literary_source['work']}" by {literary_source['author']}.
        
        About this virtue: {virtue.name} is the mean between {virtue.deficiency} (deficiency) and {virtue.excess} (excess).
        Virtue description: {virtue.description}
        
        About this work: {literary_source.get('description', '')}
        """
        
        # Add conversation context if available
        if context_messages and len(context_messages) > 0:
            prompt += "\n\nBased on the following conversation so far:\n"
            for msg in context_messages:
                role = "User" if msg.get("role") == "user" else "Assistant"
                prompt += f"{role}: {msg.get('content', '')}\n"
            
            prompt += "\nGenerate new follow-up questions that would naturally continue this conversation and explore new aspects of the virtue that haven't been covered yet."
        else:
            prompt += """
            The questions should:
            1. Explore different aspects of the virtue (definition, examples, application, etc.)
            2. Reference specific elements or characters from the literary work
            3. Connect to Martha Nussbaum's approach of using literature for ethical development
            4. Be conversational in tone
            5. Be suitable for someone engaging with virtue ethics through literature
            """
        
        prompt += """
        Format as a JSON array of question strings only, with no additional explanation.
        Make sure the questions naturally flow from the conversation and don't repeat topics already discussed.
        """
        
        return prompt

# Create a singleton instance
prompt_service = PromptService()