# SAHAYAK-AI

This repository contains a fullstack AI project with separate `frontend` and `backend` directories.

## Structure

- `backend/` - backend API and server code
- `frontend/` - React frontend
- `docs/` - documentation
- `knowledge_base/` - reference material and AI knowledge assets
- `agents/` - AI agent scripts and tools
- `prompts/` - prompt engineering and templates
- `workflows/` - workflow definitions and automation
- `database/` - database schemas or local DB files
- `assets/` - shared media, icons, and static files

## Setup

1. Create a Python virtual environment and install backend dependencies:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Install frontend dependencies:
   ```bash
   npm install
   ```

3. Run backend:
   ```bash
   uvicorn backend.main:app --reload
   ```

4. Run frontend:
   ```bash
   npm start
   ```

## Notes

- Copy `.env.example` to `.env` and update values before running.
- Add project-specific code inside `backend/` and `frontend/`.
