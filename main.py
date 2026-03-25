from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="Simple Chatbot API",
    description="A minimal FastAPI backend that accepts text and returns responses",
    version="1.0.0"
)

# Request model
class TextInput(BaseModel):
    text: str
    user_id: Optional[str] = None

# Response model
class TextResponse(BaseModel):
    input: str
    response: str
    user_id: Optional[str] = None

# Simple chatbot logic
def generate_response(user_input: str) -> str:
    """Generate a simple response based on user input."""
    user_input_lower = user_input.lower().strip()
    
    # Simple rule-based responses
    if "hello" in user_input_lower or "hi" in user_input_lower:
        return "Hello! How can I help you today?"
    elif "how are you" in user_input_lower:
        return "I'm doing great! Thanks for asking. How can I assist you?"
    elif "bye" in user_input_lower or "goodbye" in user_input_lower:
        return "Goodbye! Have a great day!"
    elif "what is your name" in user_input_lower:
        return "I'm a simple chatbot built with FastAPI."
    elif "help" in user_input_lower:
        return "I can chat with you! Just send me a message and I'll respond."
    else:
        return f"You said: '{user_input}'. That's interesting!"

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to the Simple Chatbot API",
        "docs": "/docs",
        "endpoints": {
            "chat": "POST /chat",
            "health": "GET /health"
        }
    }

@app.post("/chat", response_model=TextResponse)
async def chat(input_data: TextInput):
    """Accept text input and return a chatbot response."""
    response = generate_response(input_data.text)
    return TextResponse(
        input=input_data.text,
        response=response,
        user_id=input_data.user_id
    )

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
