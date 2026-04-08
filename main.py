from fastapi import FastAPI
from pydantic import BaseModel
from agents import run_assistant
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware

# Initialize the API
app = FastAPI(title="Multi-Agent Assistant API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows any frontend port (like 5500) to connect
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Multi-Agent Assistant API is running. Visit /docs for API documentation."}

# Define the expected input from the user
class UserRequest(BaseModel):
    prompt: str

# Define our main endpoint
@app.post("/api/chat")
async def chat_endpoint(request: UserRequest):
    user_prompt = request.prompt
    
    # Trigger the LangGraph multi-agent workflow
    print(f"\n--- New Request: {user_prompt} ---")
    results = run_assistant(user_prompt)
    
    return {
        "status": "success",
        "original_prompt": user_prompt,
        "actions_taken": results
    }

