# 🚀 Agent-Apply: Complete Setup Guide (From Scratch)

This guide takes you step-by-step through setting up, configuring, and running the entire **Agent-Apply** project from a fresh `git clone` on Windows, macOS, or Linux.

---

## 📋 Table of Contents
1. [Prerequisites](#1-prerequisites)
2. [Step 1: Clone the Repository](#2-step-1-clone-the-repository)
3. [Step 2: Backend Setup (Python & FastAPI)](#3-step-2-backend-setup-python--fastapi)
4. [Step 3: Database Setup (MongoDB)](#4-step-3-database-setup-mongodb)
5. [Step 4: Environment Variables (`.env`)](#5-step-4-environment-variables-env)
6. [Step 5: Frontend Setup (React & Vite)](#6-step-5-frontend-setup-react--vite)
7. [Step 6: Running the Full Stack Application](#7-step-6-running-the-full-stack-application)
8. [Step 7: Verification & Health Checks](#8-step-7-verification--health-checks)
9. [⚠️ Common Mistakes & How to Fix Them](#9-common-mistakes--how-to-fix-them)

---

## 1. Prerequisites

Before starting, ensure you have the following installed on your machine:

- **Python 3.10 to 3.12** (Check with `python --version` or `py --version`)
  - *Note:* Python 3.13 may have compatibility issues with certain binary packages like PyTorch/SentenceTransformers.
- **Node.js (v18+ or v20+ recommended)** & **npm** (Check with `node -v` and `npm -v`)
- **MongoDB** (Either installed locally or a free cloud cluster from [MongoDB Atlas](https://www.mongodb.com/atlas))
- **Git** (Check with `git --version`)
- **(Optional)** [Ollama](https://ollama.com/) if you want to run open-source models completely locally.

---

## 2. Step 1: Clone the Repository

Open your terminal (PowerShell, Command Prompt, or Bash) and clone the project:

```bash
git clone https://github.com/PratikParihar24/Apply-Agent.git
cd Apply-Agent
```

---

## 3. Step 2: Backend Setup (Python & FastAPI)

### 2.1 Create a Python Virtual Environment

It is critical to use a dedicated virtual environment so system libraries do not conflict.

**On Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
*(If you see `execution of scripts is disabled on this system`, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and rerun the activate command).*

**On Windows (CMD):**
```cmd
python -m venv .venv
.\.venv\Scripts\activate.bat
```

**On macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2.2 Upgrade pip
```bash
python -m pip install --upgrade pip
```

### 2.3 Install Python Dependencies
The repository contains PyTorch CPU wheels and heavy embedding libraries in `requirements.txt`:

```bash
pip install -r requirements.txt
```

> **Tip:** The first installation will download `torch`, `sentence-transformers`, `chromadb`, and `fastapi`. This might take 3–5 minutes depending on your internet connection.

---

## 4. Step 3: Database Setup (MongoDB)

Agent-Apply requires a running MongoDB database. You can pick either Option A or Option B:

### Option A: Local MongoDB
1. Download and install **MongoDB Community Server** from [MongoDB Download Center](https://www.mongodb.com/try/download/community).
2. Start the MongoDB service:
   - On Windows, it usually runs as an automatic service: `net start MongoDB`
   - Default URI: `mongodb://localhost:27017`

### Option B: Cloud (MongoDB Atlas Free Tier - Recommended)
1. Go to [MongoDB Atlas](https://www.mongodb.com/atlas) and create a free M0 cluster.
2. Under **Network Access**, add IP `0.0.0.0/0` (Allow Access from Anywhere) or your current IP.
3. Under **Database Access**, create a user (e.g. `agentadmin` and a strong password).
4. Click **Connect** -> **Drivers** (Python) and copy your connection string:
   ```text
   mongodb+srv://agentadmin:<password>@cluster0.abcde.mongodb.net/?retryWrites=true&w=majority
   ```

---

## 5. Step 4: Environment Variables (`.env`)

Create your `.env` configuration file from the template:

**Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
```

**macOS / Linux / Git Bash:**
```bash
cp .env.example .env
```

Open the newly created `.env` file in your editor and fill out the required values:

```env
# ==========================================
# 1. CORE LLM API KEYS (Provide at least one)
# ==========================================
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here

# ==========================================
# 2. EMAIL CONFIGURATION (Resend)
# ==========================================
# Get your API key from https://resend.com
RESEND_API_KEY=re_your_resend_api_key_here
RESEND_FROM_ADDRESS=apply@yourdomain.com
RESEND_WEBHOOK_SECRET=whsec_your_webhook_secret_here

# (Optional / Fallback) Gmail Credentials
GMAIL_ADDRESS=your_gmail_address_here
GMAIL_APP_PASSWORD=your_gmail_16_digit_app_password

# ==========================================
# 3. DATABASE CONFIGURATION
# ==========================================
# For Local MongoDB:
MONGODB_URI=mongodb://localhost:27017
# Or for MongoDB Atlas:
# MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
MONGODB_DB=agentapply

# ==========================================
# 4. SECURITY & AUTHENTICATION
# ==========================================
JWT_SECRET=your_super_secret_jwt_random_string_here
SECRET_KEY=YJ2fvTkpvKXqHFxyoNO1gqMEOF3YxHAjxehS0pis4zo=

# ==========================================
# 5. LOCAL LLM (Optional)
# ==========================================
OLLAMA_BASE_URL=http://localhost:11434

# ==========================================
# 6. SEARCH ENGINE APIS (Optional for Group C)
# ==========================================
GOOGLE_CSE_API_KEY=your_google_cse_api_key_here
GOOGLE_CSE_ID=your_google_cse_cx_id_here
BING_SEARCH_API_KEY=your_bing_search_api_key_here
```

> **Essential Note on Keys:**
> - You need **at least one** LLM key (`GEMINI_API_KEY`, `GROQ_API_KEY`, or local `OLLAMA_BASE_URL`).
> - `JWT_SECRET` must be set to any random secret string for session tokens and logins.

---

## 6. Step 5: Frontend Setup (React & Vite)

The UI resides in the `front-end/` folder.

1. Navigate to the frontend directory:
   ```bash
   cd front-end
   ```

2. Install dependencies:
   ```bash
   npm install
   ```
   *(Or `bun install` if you use Bun)*.

3. (Optional) Configure Frontend Environment:
   By default, the frontend targets `http://localhost:8000`. If you wish to explicitly set it or change the port, create a `front-end/.env` file:
   ```env
   VITE_API_URL=http://localhost:8000
   ```

4. Return to the root directory:
   ```bash
   cd ..
   ```

---

## 7. Step 6: Running the Full Stack Application

You need **two** terminal windows open: one for the Backend (FastAPI) and one for the Frontend (Vite).

### Terminal 1: Start Backend (FastAPI)

Make sure you are in the root directory `Agent-apply` and your virtual environment is active:

**Windows (PowerShell):**
```powershell
.\.venv\Scripts\Activate.ps1
uvicorn api.main:app --reload --reload-exclude "front-end/*" --reload-exclude "*.log" --port 8000
```
*(Or simply double-click / run `start.bat`)*

**macOS / Linux:**
```bash
source .venv/bin/activate
uvicorn api.main:app --reload --reload-exclude "front-end/*" --reload-exclude "*.log" --port 8000
```

> Backend will start at: **`http://localhost:8000`**
> Interactive Swagger API docs: **`http://localhost:8000/docs`**

---

### Terminal 2: Start Frontend (Vite Dev Server)

In a new terminal window:

```bash
cd front-end
npm run dev
```

> Frontend will start at: **`http://localhost:5173`** (or whichever port Vite displays).

---

## 8. Step 7: Verification & Health Checks

1. **Verify Backend Health:**
   - Open your browser to `http://localhost:8000/health`.
   - You should receive: `{"status": "healthy", ...}`.
2. **Explore API Documentation:**
   - Visit `http://localhost:8000/docs` to see all available endpoints (Authentication, Hunt, Resume, Community, Analytics).
3. **Open the App:**
   - Go to `http://localhost:5173`.
   - Register a new account, upload your resume (PDF), configure your search preferences, and start hunting jobs!

---

## 9. ⚠️ Common Mistakes & How to Fix Them

### ❌ Mistake 1: `Script Execution Disabled` when activating `.venv` on Windows
- **Error message:** `File ... Activate.ps1 cannot be loaded because running scripts is disabled on this system.`
- **Cause:** Windows PowerShell restricted execution policy by default.
- **Solution:**
  Run this command in PowerShell before activating:
  ```powershell
  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
  .\.venv\Scripts\Activate.ps1
  ```

---

### ❌ Mistake 2: MongoDB Connection Refused or Timeout
- **Error message:** `ServerSelectionTimeoutError: localhost:27017: [Errno 10061] No connection could be made because the target machine actively refused it`
- **Cause:** MongoDB service is not running locally, or MongoDB Atlas IP whitelist is not configured.
- **Solution:**
  - If using **Local MongoDB**:
    - Windows: Run `net start MongoDB` or start `mongod.exe`.
    - Linux: Run `sudo systemctl start mongod`.
    - Mac: Run `brew services start mongodb-community`.
  - If using **MongoDB Atlas**:
    - Check your IP Whitelist under **Network Access** in MongoDB Atlas dashboard. Ensure `0.0.0.0/0` (or your current public IP) is allowed.
    - Check that your username and password in `MONGODB_URI` are properly URL-encoded if special characters exist.

---

### ❌ Mistake 3: `SSL: CERTIFICATE_VERIFY_FAILED` on Windows with MongoDB Atlas
- **Error message:** `SSL handshake failed: certificate verify failed: unable to get local issuer certificate`
- **Cause:** Windows Python installation lacks updated CA root certificates.
- **Solution:**
  The project automatically passes `certifi.where()` for `mongodb+srv://` connections in [core/database.py](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/core/database.py). Ensure `certifi` is installed:
  ```bash
  pip install --upgrade certifi
  ```

---

### ❌ Mistake 4: Missing or Invalid LLM API Key
- **Error message:** `RuntimeError: No valid LLM provider configured` or `API key not found for Gemini/Groq`
- **Cause:** `.env` file was not created, or API keys were left with placeholder text.
- **Solution:**
  - Ensure `.env` is located in the root repository directory (not inside `api/` or `front-end/`).
  - Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/) or Groq key from [Groq Console](https://console.groq.com/).
  - Ensure no quotes or extra spaces exist around keys in `.env`, e.g.:
    ```env
    GEMINI_API_KEY=AIzaSyD...
    ```

---

### ❌ Mistake 5: PyTorch / SentenceTransformer CPU Wheel Installation Issues
- **Error message:** `ERROR: Could not find a version that satisfies the requirement torch`
- **Cause:** Using Python 3.13 before pre-built wheels are published, or network timeouts.
- **Solution:**
  - Make sure you are using Python **3.10**, **3.11**, or **3.12**.
  - Install PyTorch directly using the official PyTorch CPU wheel command:
    ```bash
    pip install torch --extra-index-url https://download.pytorch.org/whl/cpu
    pip install sentence-transformers chromadb
    ```

---

### ❌ Mistake 6: Frontend CORS or 401 Unauthorized Errors
- **Error message:** `Failed to fetch` or CORS policy blocks request in browser console.
- **Cause:**
  - Backend is not running on `http://localhost:8000`.
  - Frontend is calling the wrong URL.
- **Solution:**
  - Ensure backend terminal shows `Uvicorn running on http://0.0.0.0:8000` (or `127.0.0.1:8000`).
  - Check `front-end/src/utils/apiClient.ts` to ensure `BASE_URL` resolves to `http://localhost:8000`.
  - For 401 errors, clear your browser `localStorage` and log in / register again to refresh the JWT bearer token.

---

### ❌ Mistake 7: Resend Email Warnings
- **Error message:** `WARNING: RESEND_API_KEY not set — email sending will fail.`
- **Cause:** You haven't added a Resend API key to `.env`.
- **Solution:**
  - For searching jobs, parsing resumes, and viewing analytics, Resend is optional.
  - If you want the agent to automatically dispatch emails, register at [Resend.com](https://resend.com), verify your sending domain (or use their onboarding test address), and supply `RESEND_API_KEY` and `RESEND_FROM_ADDRESS` in `.env`.

---

## 🚀 Quick Reference Commands Cheat Sheet

| Task | Command |
|---|---|
| Activate venv (Win PS) | `.\.venv\Scripts\Activate.ps1` |
| Activate venv (Mac/Linux) | `source .venv/bin/activate` |
| Start Backend | `uvicorn api.main:app --reload --port 8000` |
| Start Frontend | `cd front-end && npm run dev` |
| Backend Docs | `http://localhost:8000/docs` |
| Frontend App | `http://localhost:5173` |
