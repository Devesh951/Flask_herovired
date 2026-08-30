# Flask Voting Application

## Project Description

This is a simple Flask-based voting application.
Users can vote for candidates through URL endpoints and view the current vote count.
The application stores votes in memory using a Python dictionary.
It also provides a reset feature to clear all votes.

---

## Installation and Setup

### Clone Repository

```bash
git clone <repository-url>
cd flask-voting-app
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

Application will run at:

```
http://localhost:5000
```

---

## API Endpoint Reference

| Endpoint | Method | Purpose | Sample Response |
|-----------|----------|----------|----------------|
| / | GET | Home page | Welcome to the App |
| /health | GET | Health check | App is running |
| /vote/<name> | GET | Add vote for candidate | JSON confirmation |
| /results | GET | View all votes | JSON vote counts |
| /reset | GET | Clear all votes | Reset confirmation |

---

## Git Workflow

All development work was completed inside the dev branch.

Workflow:

dev → testing → merge → main

Only stable and tested code was merged into the main branch.

---

## Version History

### Version 1

- Flask application created
- Home endpoint (/)
- Health endpoint (/health)

### Version 2

- Voting functionality added
- Results endpoint added
- Reset endpoint added

---

## Screenshots

### Application Running

Insert screenshot here:

<img width="1678" height="510" alt="image" src="https://github.com/user-attachments/assets/2f522243-d8b0-4ad2-93f4-9f373ea78081" />
http://localhost:5000/ 
http://localhost:5000/health
http://localhost:5000/vote/Alice
http://localhost:5000/vote/Alice
http://localhost:5000/vote/Bob
http://localhost:5000/results
http://localhost:5000/reset
http://localhost:5000/results

images/app-running.png

### GitHub Branches

Insert screenshot here:
<img width="1073" height="211" alt="image" src="https://github.com/user-attachments/assets/29437178-bd95-4229-ad20-c1a74650994c" />

images/branches.png

### Git History

Insert screenshot here:
<img width="1491" height="370" alt="image" src="https://github.com/user-attachments/assets/0170c0fc-3f40-4b5d-b807-ca156474fcac" />

images/history.png
