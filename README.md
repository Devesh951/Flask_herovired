<img width="975" height="358" alt="image" src="https://github.com/user-attachments/assets/d4ad3b94-6600-4da4-bb87-2dc80e00216b" /># Flask Voting Application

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
<img width="1705" height="516" alt="image" src="https://github.com/user-attachments/assets/8a0f2725-36a7-4e19-832a-2f93ed93c938" />
http://localhost:5000/ 
http://localhost:5000/health
http://localhost:5000/vote/Alice
http://localhost:5000/vote/Bob
http://localhost:5000/results
http://localhost:5000/reset
http://localhost:5000/results


images/app-running.png

### GitHub Branches

Insert screenshot here:
<img width="1083" height="200" alt="image" src="https://github.com/user-attachments/assets/6ca532da-1535-4f73-aab2-56a41c6e3869" />

images/branches.png

### Git History

Insert screenshot here:
<img width="1489" height="352" alt="image" src="https://github.com/user-attachments/assets/0879cb30-a27a-4f2b-9b45-66906c6ba42b" />

images/history.png
