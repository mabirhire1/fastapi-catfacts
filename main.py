from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timezone
import httpx
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

# -----------------------------
# Logging Configuration
# -----------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

# ------------------------------
# FastAPI App Initialization
# ------------------------------
app = FastAPI(
    title="User Profile with Cat Facts API",
    description="A RESTful endpoint that returns user info and a random cat fact.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Environment variables
USER_EMAIL = os.getenv("USER_EMAIL", "mayrufai@example.com")
USER_NAME = os.getenv("USER_NAME", "May Rufai")
USER_STACK = os.getenv("USER_STACK")
CATFACT_API_URL = os.getenv("CATFACT_API_URL", "https://catfact.ninja/fact")
API_TIMEOUT = float(os.getenv("API_TIMEOUT", 10.0))

@app.get("/me")
async def get_profile():
    """
    Returns user profile info and a dynamic cat fact.
    """
    # Generate ISO 8601 UTC timestamp
    timestamp = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

    try:
         # Fetch cat fact from external API
        async with httpx.AsyncClient(timeout=API_TIMEOUT) as client:
            response = await client.get(CATFACT_API_URL)
            response.raise_for_status()
            cat_data = response.json()
            fact = cat_data.get("fact", "No cat fact found.")
            logging.info("Fetched cat fact successfully")
    
        # Successful response
        return {
            "status": "success",
            "user": {
                "email": USER_EMAIL,
                "name": USER_NAME,
                "stack": USER_STACK
            },
            "timestamp": timestamp,
            "fact": fact
        }

    except httpx.TimeoutException:
        logging.error("Cat Facts API request timed out.")
        raise HTTPException(
            status_code=504,
            detail={
                "error": "Cat Facts API timeout",
                "message": "The external Cat Facts API took too long to respond.",
                "timestamp": timestamp
            },
        )

    except httpx.RequestError as e:
        logging.error(f"Network error when contacting Cat Facts API: {e}")
        # Graceful fallback with warning message
        return {
            "user": {
                "name": USER_NAME,
                "email": USER_EMAIL
            },
            "timestamp": timestamp,
            "fact": fact
        }

    except httpx.HTTPStatusError as e:
        logging.error(f"HTTP error from Cat Facts API: {e.response.status_code}")
        raise HTTPException(
            status_code=502,
            detail={
                "error": "Bad Gateway",
                "message": "Failed to retrieve data from Cat Facts API.",
                "timestamp": timestamp
            },
        )
