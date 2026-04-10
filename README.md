# Smart Rural Development Monitoring System

## Overview
This system is designed to address rural development challenges, specifically targeting **SDG 10: Reduced Inequalities**. It provides an API-driven architecture to facilitate:
1. Development project tracking
2. Budget monitoring
3. Field officer reporting
4. Impact analysis 
5. AI-powered Chatbot insights

## Tech Stack
- **Framework**: FastAPI
- **Database**: MongoDB (via Motor async driver)
- **AI Integrations**: OpenAI API

## Setup Instructions

1. **Create Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment Variables:**
   Update the `.env` file with your `MONGODB_URL` and `OPENAI_API_KEY`.

4. **Run the Application:**
   ```bash
   uvicorn app.main:app --reload
   ```

The API docs will be available at `http://127.0.0.1:8000/docs`.
