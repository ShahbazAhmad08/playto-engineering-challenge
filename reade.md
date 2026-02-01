Playto Engineering Challenge – Community Feed

A prototype community feed with threaded discussions, likes, and a dynamic leaderboard built using Django REST Framework and React.

🚀 Features

📝 Post Feed with author and like count

💬 Threaded Comments (nested replies like Reddit)

❤️ Likes with Concurrency Safety (no double-like)

🎮 Gamification (Karma System)

Post Like → +5 Karma

Comment Like → +1 Karma

🏆 Leaderboard showing Top 5 users by karma earned in the last 24 hours

🧱 Tech Stack

Backend

Django

Django REST Framework

SQLite (can be switched to PostgreSQL)

Frontend

React

Tailwind CSS

📂 Project Structure
playto-challenge/
├── backend/
│ ├── backend/ # Django settings
│ ├── feed/ # Core app (posts, comments, likes, karma)
│ ├── manage.py
│ └── db.sqlite3

⚙️ Backend Setup (Local)

# Clone repo

git clone <repo-url>
cd playto-challenge/backend

# Create & activate venv

python -m venv venv
venv\Scripts\activate # Windows

# source venv/bin/activate # Mac/Linux

# Install dependencies

pip install django djangorestframework django-cors-headers

# Run migrations

python manage.py makemigrations
python manage.py migrate

# Create admin

python manage.py createsuperuser

# Start server

python manage.py runserver

Backend runs at:

http://127.0.0.1:8000/

🔌 API Endpoints
Endpoint Method Description
/api/feed/ GET Post feed
/api/comments/<post_id>/ GET Threaded comments
/api/like/ POST Like post/comment
/api/leaderboard/ GET Top 5 users (last 24h)
🛡️ Key Engineering Decisions

No N+1 queries:
Comments are fetched in one query and nested in memory.

Concurrency-safe likes:
Database-level unique constraints + transaction.atomic().

Dynamic leaderboard:
Karma calculated from transaction history (no cached totals).

📄 Additional Docs

EXPLAINER.md → Architecture, queries, AI audit

Frontend repo / folder → React + Tailwind UI

🌐 Live Demo

Backend: (Railway / Render URL)

Frontend: (Vercel URL)

👤 Author

Shahbaz Ahmad
Frontend / Full Stack Developer
GitHub: https://github.com/ShahbazAhmad08

Portfolio: https://portfolio-shahbaz-4.vercel.app/
