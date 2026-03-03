
import os 
import httpx
from groq import Groq
from dotenv import load_dotenv
import socket

load_dotenv()

api_key = os.environ.get("GROQ_API_KEY")
# Force IPv4 for the connection
transport = httpx.HTTPTransport(local_address="0.0.0.0")
unsafe_client = httpx.Client(verify=False , transport=transport)
#Initialize the gemini 2.0 Flash Client
#client = Groq(api_key = os.environ.get("GROQ_API_KEY"),
client = Groq(api_key = api_key,
http_client=unsafe_client)

#Standard model ID for 2026
MODEL_ID = "llama-3.3-70b-versatile"
