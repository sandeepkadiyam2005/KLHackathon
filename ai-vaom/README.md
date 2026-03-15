AI-VAOM (Shopify-Backed) Voice Order Assistant 
 
Overview 
This project is a modular AI voice assistant that takes spoken orders, understands intent and entities, executes actions against Shopify, and responds with voice in real time. 
 
Quick Start 
1. Copy environment variables 
   copy .env.example .env 
2. Start Postgres with Docker Compose 
   docker compose -f infra\docker-compose.yml up -d postgres 
3. Start backend 
   cd backend 
   python -m venv .venv 
   .venv\Scripts\activate 
   pip install -r requirements.txt 
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 
4. Start frontend 
   cd frontend 
   npm install 
   npm run dev 
5. Open the voice console 
   http://localhost:3000/voice 
 
Voice Demo 
- On load the assistant speaks the greeting. 
- Click Start Mic and say: order two pizzas. 
 
Shopify Setup 
- Create a Shopify dev store. 
- Generate an Admin API access token. 
- Set SHOPIFY_SHOP and SHOPIFY_ADMIN_TOKEN in .env. 
 
Notes 
- Whisper transcription may require ffmpeg to decode webm audio. 
- If audio fails, use the text input in the voice console.
