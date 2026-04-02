# ⚡ Fast API — Sample Framework

A clean, beginner-friendly **FastAPI** project demonstrating a modular structure with routes, models, services, and configuration.

---

## 📁 Project Structure

```
Fast API (Sample framework)/
├── main.py           # App entry point — creates FastAPI instance
├── config.py         # App settings (name, version, host, port, DB URL)
├── routes.py         # API route definitions
├── service.py        # Business logic / service layer
├── model.py          # Pydantic data models
├── requirements.txt  # Python dependencies
├── venv/             # Virtual environment (not committed to git)
└── README.md         # This file
```

---

## 🚀 Getting Started

### Step 1 — Clone the Repository

```bash
git clone <your-repo-url>
cd "Fast API (Sample framework)"
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3 — Activate the Virtual Environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### Step 4 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5 — Configure Settings

Open `config.py` and update the values as needed:

```python
APP_NAME   = "Fast API Sample Framework"
VERSION    = "1.0.0"
DEBUG      = True
HOST       = "127.0.0.1"
PORT       = 8000

DATABASE_URL = "postgresql://user:password@localhost:5432/dbname"
```

### Step 6 — Run the Development Server

```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

The API will be available at: **http://127.0.0.1:8000**

---

## 📖 API Endpoints

| Method | Endpoint         | Description              |
|--------|-----------------|--------------------------|
| GET    | `/process-data` | Runs the data processing logic |
| POST   | `/create-user`  | Creates a new user       |

### Example — Create User (POST `/create-user`)

**Request Body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "secret123"
}
```

**Response:**
```json
{
  "message": "User created successfully"
}
```

---

## 🧪 Interactive API Docs

FastAPI provides built-in interactive documentation:

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/docs | Swagger UI |
| http://127.0.0.1:8000/redoc | ReDoc UI |

---

## 📦 Dependencies

| Package    | Purpose                          |
|------------|----------------------------------|
| `fastapi`  | Web framework                    |
| `uvicorn`  | ASGI server to run the app       |
| `pydantic` | Data validation via Python types |

Install all at once:
```bash
pip install -r requirements.txt
```

---

## 🛑 Stopping the Server

Press `CTRL + C` in the terminal where uvicorn is running.

---

## 🔒 .gitignore Recommendation

Add a `.gitignore` to avoid committing unnecessary files:

```
venv/
__pycache__/
*.pyc
.env
```

---

## 📝 License

This project is for learning and demonstration purposes.
