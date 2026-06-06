import json
import re
from services.llm import generate

def extract_booking(text: str):
    """Extract booking information from text using LLM."""
    
    # Strict JSON prompt for Ollama
    prompt = f"""EXTRACT BOOKING INFO

You MUST respond with ONLY valid JSON, nothing else.

Required fields: name, email, date (YYYY-MM-DD), time (HH:MM)

Text to extract from:
{text}

RESPOND WITH ONLY THIS FORMAT:
{{"name": "...", "email": "...", "date": "...", "time": "..."}}"""

    try:
        response = generate(prompt).strip()
        
        # Check if response looks like a question or conversation (sign of no model)
        if "?" in response or "provide" in response.lower() or len(response) > 500:
            return {"error": "Ollama model not responding correctly. Please ensure you have installed a model: ollama pull llama3"}
        
        # Try to extract JSON from response (in case there's extra text)
        json_match = re.search(r'\{[^{}]*\}', response)
        if json_match:
            response = json_match.group()
        
        # Parse JSON
        booking_data = json.loads(response)
        
        # Validate required fields
        required_fields = ["name", "email", "date", "time"]
        missing = [f for f in required_fields if f not in booking_data]
        
        if missing:
            return {"error": f"Missing fields: {', '.join(missing)}"}
        
        return booking_data
    
    except json.JSONDecodeError:
        # Check if response suggests no model is installed
        if "?" in response or "provide" in response.lower():
            return {"error": "Ollama model not responding. Install a model: ollama pull llama3"}
        return {"error": f"LLM did not return valid JSON. Got: {response[:100]}..."}
    except Exception as e:
        return {"error": f"Error extracting booking: {str(e)}"}