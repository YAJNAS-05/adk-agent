# tools/translation_tool.py
import logging
import json
import os
from typing import Optional, Dict, Any
import google.generativeai as genai
from utils.config import GEMINI_API_KEY, DEFAULT_MODEL

class TranslationTool:
    """A simple JSON translation tool using Gemini API."""
    
    def __init__(self):
        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel(DEFAULT_MODEL)
    
    def translate_json(self, input_json_path: str, output_json_path: str = None) -> dict:
        """
        Translate JSON file using Gemini API.
        
        Args:
            input_json_path (str): Path to input JSON file
            output_json_path (str, optional): Path to save translated JSON
            
        Returns:
            dict: Translated JSON data
        """
        # Read input JSON
        with open(input_json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        target_language = data['target_language']
        
        # Get texts to translate
        if 'text' in data:
            texts = [data['text']]
            is_single = True
        else:
            texts = data['texts']
            is_single = False
        
        # Translate with Gemini
        prompt = f"""Translate the following texts to {target_language}. Return ONLY a JSON array with the translations, no markdown formatting or extra text: {json.dumps(texts)}"""
        response = self.model.generate_content(prompt)
        
        # Clean the response text to extract JSON
        response_text = response.text.strip()
        
        # Remove markdown code blocks if present
        if response_text.startswith('```'):
            lines = response_text.split('\n')
            response_text = '\n'.join(lines[1:-1])  # Remove first and last lines
        
        # Remove any "json" language identifier
        if response_text.startswith('json'):
            response_text = response_text[4:].strip()
        
        translations = json.loads(response_text)
        
        # Build result
        if is_single:
            result = {"translated_text": translations[0]}
        else:
            result = {"translated_texts": translations}
        
        # Save to output file if specified
        if output_json_path:
            with open(output_json_path, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
        
        return result
        
