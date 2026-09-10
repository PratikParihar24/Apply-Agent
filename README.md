# ApplyAgent 🤖

> **Autonomous Job Application & Cold Outreach Platform** — Semantic resume parsing with RAG, multi-engine job & company discovery, AI-tailored resume reconstruction, personalized outreach generation with multi-provider LLM fallback, Resend email dispatch with tracking webhooks, and automatic IMAP reply detection.

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-19-61DAFB?style=flat&logo=react&logoColor=black)](https://react.dev)
[![TanStack](https://img.shields.io/badge/TanStack-Router_%26_Start-FF4154?style=flat&logo=react-query&logoColor=white)](https://tanstack.com)
[![TailwindCSS](https://img.shields.io/badge/TailwindCSS-v4-38B2AC?style=flat&logo=tailwind-css&logoColor=white)](https://tailwindcss.com)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_DB-FF6B35?style=flat)](https://trychroma.com)
[![LangChain](https://img.shields.io/badge/LangChain-Orchestration-1C3C3C?style=flat)](https://langchain.com)
[![Resend](https://img.shields.io/badge/Resend-Email_API-000000?style=flat&logo=resend&logoColor=white)](https://resend.com)
[![MongoDB](https://img.shields.io/badge/MongoDB-Motor_Async-47A248?style=flat&logo=mongodb&logoColor=white)](https://www.mongodb.com)

---

## 📑 Table of Contents

- [What is ApplyAgent?](#-what-is-applyagent)
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [How It Works (End-to-End Flow)](#-how-it-works-end-to-end-flow)
- [Multi-Agent & Core System Breakdown](#-multi-agent--core-system-breakdown)
- [Project Directory Structure](#-project-directory-structure)
- [Prerequisites & System Requirements](#-prerequisites--system-requirements)
- [Comprehensive Setup & Configuration Guide](#-comprehensive-setup--configuration-guide)
  - [1. Clone Repository](#1-clone-repository)
  - [2. Backend Setup (FastAPI + Python Virtualenv)](#2-backend-setup-fastapi--python-virtualenv)
  - [3. Frontend Setup (React 19 + TanStack Start)](#3-frontend-setup-react-19--tanstack-start)
  - [4. Environment Variables Configuration (`.env`)](#4-environment-variables-configuration-env)
  - [5. External Service Integrations Setup](#5-external-service-integrations-setup)
- [Running the Application](#-running-the-application)
- [API Reference](#-api-reference)
- [Database Models & Collections](#-database-models--collections)
- [Troubleshooting & FAQ](#-troubleshooting--faq)
- [Contributing](#-contributing)
- [Author & License](#-author--license)

---

## 💡 What is ApplyAgent?

Applying for software and tech jobs manually is repetitive, tedious, and time-consuming. Generic spray-and-pray applications get filtered out by Applicant Tracking Systems (ATS), while manual tailoring takes hours per listing.

**ApplyAgent** turns your job hunt into an autonomous, intelligent pipeline:
1. **Understands Your Experience**: Parses your resume PDF, extracts structured career sections, generates embeddings, and indexes them in ChromaDB.
2. **Discovers Verified Opportunities**: Searches direct company career pages and live job postings via DuckDuckGo, Google CSE, and Bing Search with anti-bot resilience, extracting HR contacts and job descriptions.
3. **Tailors via RAG**: Extracts the core requirements of each discovered role and reconstructs your bullet points specifically highlighting matching strengths.
4. **Generates High-Converting Outreach**: Crafts targeted cover letters, email subjects, and professional pitches using a self-healing LLM chain (**Gemini -> Groq -> OpenRouter -> Local Ollama**).
5. **Dispatches & Tracks**: Sends professional HTML emails with your resume attached via **Resend API**, captures open/click events via **Svix Webhooks**, and detects recruiter replies automatically via background **IMAP monitoring**.
6. **Analytics & Application CRM**: Tracks application lifecycle stages (`applied`, `viewed`, `replied`, `interview`, `rejected`) in an interactive analytics dashboard.

---

## ✨ Key Features

- **Semantic Resume Parsing & ChromaDB Vector Store**:
  - Automatically splits resumes into semantically coherent chunks using section-aware boundaries (`Experience`, `Skills`, `Education`, `Projects`).
  - Embeds chunks using `all-MiniLM-L6-v2` (`sentence-transformers`) and stores them in ChromaDB.
- **Dual Hunt Modes**:
  - **Live Job Listings Mode** (`JobListingAgent`): Aggregates recent listings from Google Jobs RSS, Remotive, WeWorkRemotely, and web queries with fallback location expansion.
  - **Direct Company Discovery Mode** (`SearchAgent`): Uncovers companies matching your target domain, filters out spammy job boards, locates official career pages, and finds verified recruiter/HR emails.
- **Asynchronous Live Company Enrichment**:
  - Automatically extracts missing company websites, career portals, company mission descriptions, and recruiter contact addresses in the background without stalling the live hunt stream.
- **Real-Time Streaming Dashboard (SSE)**:
  - Discovered listings stream live into the frontend via Server-Sent Events (SSE). Search sessions can be gracefully paused or cancelled in real time.
- **Multi-LLM Resilience & Smart Router**:
  - Native support for **Google Gemini (2.0 Flash / 1.5 Flash)**, **Groq (Llama-3.3-70B-Versatile)**, **OpenRouter**, and **Local Ollama (`llama3.2:1b`)**.
  - Users can configure personal API keys in settings; keys are encrypted at rest with Fernet (`cryptography`).
- **One-Click Application Dispatch**:
  - Formats cover letters into clean, responsive HTML emails.
  - Automatically attaches your original uploaded PDF resume.
  - Delivers via high-reputation Resend email infrastructure with fallback sender logic.
- **Email Status & Reply Tracking**:
  - **Resend Webhook Integration**: Verifies incoming webhooks with Svix to instantly update application statuses to `viewed` when emails are opened or clicked.
  - **Automated IMAP Monitor**: Connects securely to your mailbox to monitor incoming recruiter responses and updates statuses to `replied`.
- **Application Analytics & Insights**:
  - Live charts showing conversion funnels, recent application timeline, top applied roles, and LLM distribution breakdown.
- **Community Forum**:
  - Share interview tips, job referrals, and success stories with likes and real-time interaction.

---

## 🏗️ System Architecture

```
┌────────────────────────────────────────────────────────────────────────┐
│                        React 19 Frontend                               │
│     (Vite + TanStack Router & Start + TailwindCSS v4 + Radix UI)       │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ REST API + SSE Stream
┌───────────────────────────────────▼────────────────────────────────────┐
│                            FastAPI Backend                             │
│  /api/auth   /api/resume   /api/hunt   /api/applications  /api/settings│
│  /api/analytics   /api/community       /api/webhooks/resend            │
└───────┬───────────────┬───────────────────┬─────────────────┬──────────┘
        │               │                   │                 │
┌───────▼───────┐ ┌─────▼───────┐ ┌─────────▼────────┐  ┌─────▼──────────┐
│   MongoDB     │ │  ChromaDB   │ │  Resend Email &  │  │  IMAP Monitor  │
│(Users, Resumes│ │(Vector Store│ │  Svix Webhooks   │  │ (Gmail Inbox   │
│ Hunts, Apps,  │ │all-MiniLM-  │ │ (Dispatch, Open/ │  │  Recruiter     │
│  Community)   │ │  L6-v2)     │ │  Click Tracking) │  │  Replies)      │
└───────────────┘ └─────────────┘ └──────────────────┘  └────────────────┘
                                  ┌──────────────────┐
                                  │   Multi-Engine   │
                                  │   Search Layer   │
                                  │(DDGS, Google CSE,│
                                  │  Bing Search)    │
                                  └─────────┬────────┘
                                            │
                                  ┌─────────▼────────┐
                                  │   LLM Router     │
                                  │ Gemini 2.0 Flash │
                                  │ Groq (Llama-3.3) │
                                  │ OpenRouter       │
                                  │ Ollama (Local)   │
                                  └──────────────────┘
```

---

## 🔄 How It Works (End-to-End Flow)

```
1. Upload Resume PDF
   └─► ResumeProcessor extracts text, detects sections, chunks content (~300 words),
       generates embeddings (all-MiniLM-L6-v2), and persists to ChromaDB collection.

2. Initiate Job Hunt
   └─► User selects role, location, target company size, mode, and tone of outreach.
   └─► FastAPI spawns a background worker thread and creates an SSE channel.
   └─► JobListingAgent / SearchAgent queries search engines & job feeds concurrently.
   └─► ShortlisterAgent scores relevance (1–10) based on resume summary match.
   └─► Discovered companies stream live to the client via SSE.
   └─► Background thread runs `enrich_company()` to resolve websites and HR emails.

3. AI Generation
   └─► TailorAgent embeds the company job description and queries ChromaDB for the
       most semantically aligned resume sections, rewriting bullets for fit.
   └─► WriterAgent builds a role-targeted cover letter, email subject, and email body
       using Gemini / Groq / OpenRouter / Ollama.

4. Email Dispatch
   └─► User reviews outreach materials and clicks "Send Application".
   └─► SendingAgent dispatches the HTML email with the resume PDF via Resend API.
   └─► An application record is created in MongoDB with status `applied`.

5. Feedback Loop & Tracking
   └─► When recruiter opens/clicks the email, Resend triggers the webhook.
       FastAPI + Svix verifies signature and flags application as `viewed`.
   └─► When recruiter replies, IMAP Monitor scans inbox threads, matches the
       email references/headers, and transitions the application to `replied`.
```

---

## 🤖 Multi-Agent & Core System Breakdown

| Agent / Core Module | File | Responsibility |
|---|---|---|
| **ResumeProcessor** | [`agents/resume_processor.py`](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/agents/resume_processor.py) | PDF parsing (`pypdf`, `pdfplumber`, `pymupdf`), section detection, text chunking, and ChromaDB vector indexing. |
| **SearchAgent** | [`agents/search_agent.py`](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/agents/search_agent.py) | Discovers official company domains, careers pages, and HR contact emails using DuckDuckGo, Google CSE, and Bing Search. |
| **JobListingAgent** | [`agents/job_listing_agent.py`](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/agents/job_listing_agent.py) | Aggregates live job listings across Google Jobs RSS, Remotive, WeWorkRemotely, and web queries with fallback location expansion. |
| **ShortlisterAgent** | [`agents/shortlister_agent.py`](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/agents/shortlister_agent.py) | Performs fast heuristic and keyword fit scoring (1–10) between job titles, descriptions, and the candidate's resume summary. |
| **TailorAgent** | [`agents/tailor_agent.py`](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/agents/tailor_agent.py) | RAG-driven resume adaptation: retrieves relevant resume chunks from ChromaDB and rewrites bullet points to match the target JD. |
| **WriterAgent** | [`agents/writer_agent.py`](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/agents/writer_agent.py) | Produces personalized cover letters, email bodies, and email subjects adhering to selected tone styles (`casual`, `formal`, `direct`). |
| **SendingAgent** | [`agents/sending_agent.py`](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/agents/sending_agent.py) | Formats HTML emails and delivers applications with attached PDF resumes via Resend API. |
| **Company Enrichment** | [`utils/enrichment.py`](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/utils/enrichment.py) | Background worker that enriches company records with corporate websites, career pages, descriptions, and HR emails. |
| **IMAP Monitor** | [`utils/imap_monitor.py`](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/utils/imap_monitor.py) | Asynchronously inspects user email inboxes for recruiter responses to active applications. |
| **LLM Router** | [`core/llm_router.py`](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/core/llm_router.py) | Unified abstraction layer across Ollama, Gemini, Groq, and OpenRouter with automatic failover and key decryption. |
| **Encryption** | [`utils/encryption.py`](file:///c:/Users/prati/OneDrive/Desktop/Agent-apply/utils/encryption.py) | AES Fernet symmetric encryption for securing user-provided API credentials stored in MongoDB. |

---

## 🗂️ Project Directory Structure

```
Agent-apply/
├── .env                              # Environment configuration (ignored in git)
├── .env.example                      # Reference template for all environment keys
├── requirements.txt                  # Python dependencies
├── start.bat                         # Windows quick-start launcher script
├── theory.md                         # Architecture and theoretical foundation
├── context.md                        # Active project status & state documentation
│
├── api/                              # FastAPI Application Layer
│   ├── main.py                       # FastAPI entrypoint, middlewares, lifespan & routing
│   └── routes/
│       ├── auth.py                   # Register, login, token refresh, user profile
│       ├── resume.py                 # PDF upload, parse triggering, active resume query
│       ├── hunt.py                   # SSE search stream, cancel, generate, send, webhooks, CRM
│       ├── settings.py               # User settings and encrypted API key management
│       ├── analytics.py              # Application funnel metrics and status distributions
│       └── community.py              # Community posts and social feed
│
├── agents/                           # Autonomous AI Agents
│   ├── resume_processor.py           # Multi-engine PDF parser & ChromaDB embedder
│   ├── search_agent.py               # Targeted web scraping & company finder
│   ├── job_listing_agent.py          # Aggregated live job feeds & search crawler
│   ├── shortlister_agent.py          # Candidate-to-job relevance fit scorer
│   ├── tailor_agent.py               # RAG-based resume re-structurer
│   ├── writer_agent.py               # Personalized cover letter & email writer
│   └── sending_agent.py              # Resend email dispatcher with PDF attachment
│
├── core/                             # Core Infrastructure & Services
│   ├── auth.py                       # JWT generation, token decoding & bcrypt password hashing
│   ├── database.py                   # Motor (async MongoDB) connection & index setup
│   ├── embedder.py                   # SentenceTransformer lazy loader & caching
│   └── llm_router.py                 # Multi-provider LLM resolver & fallback chain
│
├── config/
│   └── settings.py                   # Centralized application configuration & defaults
│
├── utils/
│   ├── encryption.py                 # Fernet symmetric encryption utilities
│   ├── enrichment.py                 # Background company enrichment pipeline
│   └── imap_monitor.py               # IMAP client for recruiter reply tracking
│
├── data/                             # Local persistence (ChromaDB vectors, uploaded resumes)
│
└── front-end/                        # Modern Web Dashboard
    ├── package.json                  # React 19, TanStack Start & Router dependencies
    ├── vite.config.ts                # Vite config with TanStack & Tailwind integrations
    ├── src/
    │   ├── api/                      # Backend API client & fetch wrappers
    │   ├── components/               # Reusable UI components & Radix primitives
    │   ├── context/                  # AuthContext & global state providers
    │   ├── hooks/                    # Custom React hooks (theme, debouncing, queries)
    │   └── routes/                   # File-based routes
    │       ├── index.tsx             # Landing & overview dashboard
    │       ├── hunt.tsx              # Real-time hunt interface with live SSE stream
    │       ├── applications.tsx      # Application CRM table with status management
    │       ├── profile.tsx           # Resume preview and profile management
    │       ├── settings.tsx          # LLM selection & API keys configuration
    │       ├── community.tsx         # Community posts & sharing
    │       ├── login.tsx             # User authentication login
    │       └── register.tsx          # New user registration
```

---

## 💻 Prerequisites & System Requirements

Before setting up the project, make sure you have the following installed:

- **Operating System**: Windows 10/11, macOS, or Linux.
- **Python**: Version `3.11` or `3.12` ([Download Python](https://www.python.org/downloads/)).
- **Node.js**: Version `18.x` or `20.x` LTS ([Download Node.js](https://nodejs.org/)).
- **Package Managers**: `npm`, `yarn`, `pnpm`, or `bun`.
- **Database**: 
  - Local **MongoDB Community Server** (v6.0+) or a free **MongoDB Atlas** cloud cluster ([MongoDB Atlas](https://www.mongodb.com/atlas)).
- **API Keys & Accounts**:
  - [Google AI Studio](https://aistudio.google.com/) — For free Gemini 2.0 Flash API keys.
  - [Resend](https://resend.com/) — For email dispatch (includes free tier with 100 emails/day).
  - *(Optional)* [Groq](https://console.groq.com/) — For high-speed Llama-3.3 inference.
  - *(Optional)* [OpenRouter](https://openrouter.ai/) — For multi-model cloud inference.
  - *(Optional)* [Ollama](https://ollama.com/) — If you plan to run local models offline.
  - *(Optional)* Google Custom Search Engine (CSE) & Azure Bing Search keys for enhanced discovery volume.

---

## 🛠️ Comprehensive Setup & Configuration Guide

### 1. Clone Repository

```bash
git clone https://github.com/PratikParihar24/Apply-Agent.git
cd Agent-apply
```

---

### 2. Backend Setup (FastAPI + Python Virtualenv)

#### Step 2.1: Create and Activate Virtual Environment

**On Windows (PowerShell / Command Prompt):**
```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

**On macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Step 2.2: Upgrade Pip & Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> [!NOTE]
> `requirements.txt` contains PyTorch CPU wheels (`--extra-index-url https://download.pytorch.org/whl/cpu`) and `sentence-transformers` for local embedding calculation without requiring a dedicated GPU.

---

### 3. Frontend Setup (React 19 + TanStack Start)

Open a new terminal window, navigate to the `front-end` directory, and install npm packages:

```bash
cd front-end
npm install
```

*(Alternatively, you can use `bun install` or `pnpm install`)*.

---

### 4. Environment Variables Configuration (`.env`)

In the **root directory** of `Agent-apply`, create a `.env` file (you can copy `.env.example` as a starting point):

```bash
cp .env.example .env
```

Here is a full breakdown of every variable supported:

```env
# =================================================================
# 1. CORE LLM CONFIGURATION
# =================================================================
# Primary recommended model: Google Gemini 2.0 Flash / 1.5 Flash
GEMINI_API_KEY=your_gemini_api_key_here

# High-speed fallback: Groq API Key (Llama 3.3 70B)
GROQ_API_KEY=your_groq_api_key_here

# Multi-model cloud fallback
OPENROUTER_API_KEY=your_openrouter_api_key_here

# Local LLM Fallback (Ollama)
OLLAMA_BASE_URL=http://localhost:11434

# =================================================================
# 2. EMAIL DISPATCH & TRACKING (RESEND)
# =================================================================
# Get your API key from https://resend.com/api-keys
RESEND_API_KEY=re_your_resend_api_key_here

# The verified sender email address or domain configured in Resend
# For testing on the free tier, use: onboarding@resend.dev
RESEND_FROM_ADDRESS=onboarding@resend.dev

# Webhook secret from Resend Dashboard -> Webhooks (for email open/click tracking)
RESEND_WEBHOOK_SECRET=whsec_your_webhook_secret_here

# =================================================================
# 3. DATABASE CONFIGURATION (MONGODB)
# =================================================================
# Local MongoDB instance:
MONGODB_URI=mongodb://localhost:27017
# Or MongoDB Atlas Connection String:
# MONGODB_URI=mongodb+srv://<username>:<password>@cluster0.mongodb.net/?retryWrites=true&w=majority

MONGODB_DB=Apply-Agent

# =================================================================
# 4. SECURITY & ENCRYPTION
# =================================================================
# Secret key used for signing user authentication JWT tokens
JWT_SECRET=super-secret-jwt-key-replace-in-production

# Fernet 32-byte url-safe base64 key used to encrypt user credentials at rest
# Generate one using Python:
# python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
SECRET_KEY=generate_and_paste_fernet_key_here

# =================================================================
# 5. RECRUITER REPLY TRACKING (IMAP)
# =================================================================
# Gmail address and 16-character App Password to monitor for replies
GMAIL_ADDRESS=your_email@gmail.com
GMAIL_APP_PASSWORD=your_16_char_app_password

# =================================================================
# 6. OPTIONAL SEARCH ENGINES (ENHANCED VOLUME)
# =================================================================
GOOGLE_CSE_API_KEY=your_google_custom_search_api_key
GOOGLE_CSE_ID=your_custom_search_engine_cx_id
BING_SEARCH_API_KEY=your_azure_bing_search_api_key
```

---

### 5. External Service Integrations Setup

#### 🔑 A. Google Gemini API (Recommended & Free)
1. Go to [Google AI Studio](https://aistudio.google.com/).
2. Sign in with your Google account.
3. Click **"Create API Key"**.
4. Copy and paste it into `GEMINI_API_KEY` in your `.env`.

#### 📧 B. Resend Email Setup
1. Sign up at [Resend.com](https://resend.com).
2. Generate an API key under **API Keys** and set it as `RESEND_API_KEY`.
3. If using a custom domain:
   - Add your domain under **Domains** and complete DNS verification (SPF, DKIM, DMARC).
   - Set `RESEND_FROM_ADDRESS=careers@yourdomain.com`.
4. If testing without a custom domain:
   - Set `RESEND_FROM_ADDRESS=onboarding@resend.dev`.
   - In test mode, Resend sends only to your verified account email address.

#### 🔔 C. Resend Webhooks Setup (Email Open & Click Tracking)
1. Under your Resend dashboard, navigate to **Webhooks** -> **Add Webhook**.
2. Set Endpoint URL to: `https://your-public-backend-url/api/webhooks/resend` *(Use [ngrok](https://ngrok.com/) for local development: e.g. `https://xxxx.ngrok-free.app/api/webhooks/resend`)*.
3. Subscribe to events: `email.opened` and `email.clicked`.
4. Copy the **Signing Secret** (`whsec_...`) into `RESEND_WEBHOOK_SECRET` in `.env`.

#### 📬 D. Gmail App Password Setup (IMAP Reply Monitoring)
1. Go to [Google Account Security](https://myaccount.google.com/security).
2. Ensure **2-Step Verification** is turned ON.
3. Search for **App Passwords** or visit [App Passwords](https://myaccount.google.com/apppasswords).
4. Create an app named `ApplyAgent`.
5. Copy the 16-character password into `GMAIL_APP_PASSWORD` in `.env`.

#### 🔐 E. Generating the Symmetric Encryption Key (`SECRET_KEY`)
Run this single command in your terminal:
```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```
Copy the generated string into `SECRET_KEY` in `.env`.

---

## 🚀 Running the Application

### Option 1: Automated Launch (Windows)

Use the built-in batch script:
```cmd
start.bat
```
This launches Uvicorn on `http://localhost:8000` with hot-reloading enabled, configured concurrency limits, and exclusion of frontend asset directories.

---

### Option 2: Manual Backend Execution

With your virtual environment activated:
```bash
uvicorn api.main:app --reload --port 8000
```
- API Base URL: `http://localhost:8000`
- Interactive OpenAPI Docs: `http://localhost:8000/docs`
- Redoc Documentation: `http://localhost:8000/redoc`

---

### Option 3: Launching the Frontend

In a separate terminal:
```bash
cd front-end
npm run dev
```
Open your browser at `http://localhost:5173`.

> [!TIP]
> By default, the frontend client connects to `http://localhost:8000`. If your backend runs on a different port or host, set `VITE_API_URL` in your environment or in `front-end/.env`.

---

## 📡 API Reference

### 🔐 Authentication (`/api/auth`)
| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| `POST` | `/api/auth/register` | No | Register a new user (`email`, `password`, `name`). Returns JWT. |
| `POST` | `/api/auth/login` | No | Authenticate user credentials. Returns JWT & initiates IMAP reply check in background. |
| `GET` | `/api/auth/me` | Yes | Get authenticated user profile and job hunt preferences. |
| `PUT` | `/api/auth/update` | Yes | Update target role & location preferences. |

### 📄 Resume Management (`/api/resume`)
| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| `POST` | `/api/resume/upload` | Yes | Upload PDF resume, parse sections, generate vector embeddings, and save to ChromaDB. |
| `GET` | `/api/resume/active` | Yes | Fetch active resume metadata, extracted sections, and summary. |

### 🎯 Job Hunt & Dispatch (`/api/hunt` & `/api/...`)
| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| `POST` | `/api/hunt/start` | Yes | Start a hunt session (`role`, `location`, `max_results`, `mode`, `company_size`, `writing_style`). |
| `GET` | `/api/hunt/stream/{job_id}` | Yes | **Server-Sent Events (SSE)** stream delivering live discoveries and company enrichment. |
| `POST` | `/api/hunt/stop` | Yes | Cancel an ongoing hunt and terminate background search workers. |
| `GET` | `/api/hunt/preferences` | Yes | Fetch saved hunt parameters for the current user. |
| `POST` | `/api/generate/{company_id}` | Yes | RAG tailoring + WriterAgent generation of cover letter, email body, and subject. |
| `POST` | `/api/send/{company_id}` | Yes | Send tailored application package via Resend API with PDF attachment. |

### 📊 Applications CRM & Status (`/api/applications`)
| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| `GET` | `/api/applications` | Yes | List all submitted applications with current statuses and history logs. |
| `GET` | `/api/applications/detail/{id}` | Yes | Full application detail view including generated outreach & resume text. |
| `PUT` | `/api/applications/{id}/status` | Yes | Update status (`applied`, `viewed`, `replied`, `interview`, `rejected`). |
| `DELETE` | `/api/applications/{id}` | Yes | Delete application record from user CRM. |
| `POST` | `/api/applications/check-replies`| Yes | Manually trigger IMAP inbox scan for recruiter responses. |

### 📈 Analytics & Metrics (`/api/analytics`)
| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| `GET` | `/api/analytics` | Yes | Aggregated metrics: total applications, status breakdown, 30-day activity, top roles, and LLM distribution. |

### ⚙️ User Settings (`/api/settings`)
| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| `GET` | `/api/settings` | Yes | Retrieve user settings with masked API keys. |
| `PUT` | `/api/settings` | Yes | Update LLM preferences and store encrypted personal keys (`gemini`, `groq`, `openrouter`, `resend`, `gmail`). |

### 🌐 Webhooks & System Status
| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| `POST` | `/api/webhooks/resend` | Signature | Resend webhook listener for `email.opened` and `email.clicked` events. |
| `GET` | `/` | No | Basic healthcheck endpoint. |
| `GET` | `/api/cron` | No | Keep-alive ping endpoint. |
| `GET` | `/api/status` | No | Global resume processor readiness state. |

---

## 🗄️ Database Models & Collections

ApplyAgent uses **MongoDB** as its primary persistent document store:

- **`users`**: User account credentials, hashed password, preferences, and encrypted user API keys.
- **`resumes`**: Active and historical resume records, extracted section summaries, and chunk counters.
- **`hunt_sessions`**: Session metadata, user hunt queries, active status, and timestamps.
- **`companies`**: Discovered companies and job listings, fit scores, scraped descriptions, enriched HR contacts, and generated outreach materials.
- **`applications`**: Application CRM tracking documents, status history logs (`applied` -> `viewed` -> `replied` -> `interview`), Resend `message_id`, and full email body snapshots.
- **`community_posts`**: Community board posts, author info, likes arrays, and tags.

Vector embeddings are independently persisted in **ChromaDB** inside `./data/resume_db/`.

---

## ❓ Troubleshooting & FAQ

### 1. "Failed to process resume PDF"
- Ensure your PDF contains actual selectable text (not scanned images without OCR).
- Verify permissions on the `./data/` folder.

### 2. "Resend API key or From Address not configured"
- Check that `RESEND_API_KEY` is present in your `.env`.
- If using a custom domain in `RESEND_FROM_ADDRESS`, ensure DNS records are verified in your Resend dashboard.
- On the Resend free test tier, use `onboarding@resend.dev` and note that Resend only delivers to your account's registered email address.

### 3. "Invalid SECRET_KEY provided"
- Generate a proper 32-byte Fernet key:
  ```bash
  python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
  ```
- Paste the output directly into `SECRET_KEY` in `.env`.

### 4. Search agent returns few or no results
- DuckDuckGo occasionally rate-limits rapid automated requests. Add `GOOGLE_CSE_API_KEY` + `GOOGLE_CSE_ID` or `BING_SEARCH_API_KEY` in `.env` to enable multi-engine fallback and higher query throughput.

### 5. IMAP reply monitor is not finding replies
- Verify that you are using a **Google App Password**, NOT your regular Google account password.
- Make sure IMAP access is enabled in your Gmail settings under **Settings -> Forwarding and POP/IMAP -> IMAP Access**.

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository.
2. Create your feature branch:
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. Commit your changes:
   ```bash
   git commit -m "feat: add amazing feature"
   ```
4. Push to the branch:
   ```bash
   git push origin feature/amazing-feature
   ```
5. Open a Pull Request.

---

## 👤 Author & License

- **Author**: [Pratik Parihar](https://github.com/PratikParihar24)
- **Repository**: [https://github.com/PratikParihar24/Apply-Agent](https://github.com/PratikParihar24/Apply-Agent)
- **License**: Released under the [MIT License](LICENSE).

---

<div align="center">
  <sub>Built with ❤️ to streamline the tech job hunt. If you find this project helpful, please star the repository! ⭐</sub>
</div>
