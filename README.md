# 🎯 CareerAI — AI Career Guidance System v2

A full-stack web app that uses Machine Learning to recommend careers, analyze skill gaps, connect students with mentors, and generate personalized roadmaps.

---

## 🆕 New Features in v2

| Feature | Description |
|---------|-------------|
| 🔐 JWT Auth | Secure register/login with token-based sessions |
| 🧠 8-Question Quiz | Covers subject, work style, strength, goal, environment, education, hours, team |
| 🎯 Skill Gap Analysis | Shows missing, partial, and strong skills for each career |
| 👨‍💼 Mentor Connect | 6 industry mentors matched to career fields |
| 🔖 Saved Careers | Bookmark and manage favorite careers per user |
| 📊 Skill Tracker | Log and track progress on individual skills with a visual slider |
| 📄 Resume Tips | Career-specific resume writing tips (5 per career) |
| 🎤 Interview Prep | Tailored interview tips for each career path |
| 🏢 Top Companies | Hiring companies for each career with direct LinkedIn job links |
| 🔍 Career Explorer | Browse/search/filter all 10 career paths by category |
| 📈 Admin Dashboard | Analytics — quiz counts, top careers, recent activity |
| 10 Career Paths | SE, Data Scientist, UX Designer, Doctor, BA, Teacher, Civil Engineer, Content Creator, Product Manager, Cybersecurity |

---

## 📁 Project Structure

```
career-guidance/
├── backend/
│   ├── app.py                    ← Flask entry point + JWT config
│   ├── database.py               ← SQLAlchemy instance
│   ├── requirements.txt
│   ├── models/
│   │   └── models.py             ← User, Career, QuizResult, Mentor, Bookmark, SkillProgress
│   ├── routes/
│   │   ├── auth_routes.py        ← Register, Login, Profile update
│   │   ├── career_routes.py      ← CRUD + search + categories
│   │   ├── quiz_routes.py        ← 8 questions + AI submit + history
│   │   ├── mentor_routes.py      ← List + filter mentors
│   │   ├── bookmark_routes.py    ← Save/remove bookmarks per user
│   │   ├── skill_routes.py       ← Upsert + track skill progress
│   │   └── dashboard_routes.py   ← Admin stats + analytics
│   └── utils/
│       ├── ml_engine.py          ← Cosine similarity + skill gap analysis
│       └── seed.py               ← 10 careers + 6 mentors seed data
│
└── frontend/
    └── index.html                ← Full React 18 SPA (no build step)
```

---

## 🚀 How to Run

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
pip install -r requirements.txt
python app.py
# → Runs at http://localhost:5000
```

### Frontend
Open `frontend/index.html` directly in your browser.
No build step needed. Uses CDN React + Babel.

---

## 🔗 Full API Reference

### Auth  `/api/auth`
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /register | Register or auto-login existing user |
| POST | /login | Login with email + password |
| GET | /me | Get current user (JWT) |
| PUT | /profile | Update name, education, skills |

### Quiz  `/api/quiz`
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /questions | Get all 8 quiz questions |
| POST | /submit | Submit answers → get AI matches + skill gaps |
| GET | /result/:id | Fetch saved result by ID |
| GET | /history | Recent quiz submissions |

### Careers  `/api/careers`
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | All careers (filter by ?category=) |
| GET | /:id | Single career detail |
| GET | /search?q= | Full-text search |
| GET | /categories | List all categories |
| POST | / | Create career (admin) |
| PUT | /:id | Update career |
| DELETE | /:id | Delete career |

### Mentors  `/api/mentors`
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | All mentors (filter by ?field=) |
| GET | /:id | Single mentor |

### Bookmarks  `/api/bookmarks`
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /?user_id= | Get user's bookmarks |
| POST | / | Add bookmark |
| DELETE | /:id | Remove bookmark |

### Skills  `/api/skills`
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /?user_id= | Get user's tracked skills |
| POST | / | Add or update skill level |

### Dashboard  `/api/dashboard`
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /stats | Total quizzes, careers, users, top careers |

---

## 🤖 ML Engine Details

**Algorithm:** Cosine Similarity between binary feature vectors

**8 input dimensions:**
- Subject preference (stem / arts / humanities / commerce)
- Work style (tech / people / research / creative)
- Strength (analytical / communication / leadership / empathy)
- Career goal (salary / impact / innovation / balance)
- Work environment (corporate / remote / field / academic)
- Education level (school / diploma / ug / pg)
- Weekly hours (less_40 / 40_50 / 50_plus / any)
- Team size preference (solo / small_team / large_team / any)

**Score formula:**
```
match_score = 40 + (cosine_similarity × 56)   →  range: 40% – 96%
```

**Skill Gap Analysis:**
- Compares user's self-reported skills vs career's required skills
- Categorizes each skill as: Strong ✅ / Partial ⚡ / Missing ❌
- Computes readiness % = (strong + 0.5×partial) / total_skills × 100

---

## 🗄️ Database Schema

**6 Tables:**
- `users` — id, name, email, password_hash, education, current_skills, interests
- `careers` — id, name, icon, category, description, salary, tags, skills, roadmap, courses, resume_tips, interview_tips, top_companies, related_careers
- `quiz_results` — id, user_id, answers, top_career, match_score, all_matches, skill_gaps
- `mentors` — id, name, title, company, career_field, experience_years, bio, rating, sessions_done
- `bookmarks` — id, user_id, career_id, notes
- `skill_progress` — id, user_id, skill_name, level (0–100), target_career

---

## ⚙️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18 (CDN), Babel Standalone |
| Backend | Python 3, Flask |
| Auth | Flask-JWT-Extended |
| Database | SQLite via SQLAlchemy |
| ML Engine | NumPy (cosine similarity) |
| API | REST JSON |
| CORS | Flask-CORS |

---

## 🎓 10 Career Paths Included
1. Software Engineer
2. Data Scientist
3. UX / Product Designer
4. Doctor / Healthcare
5. Business Analyst
6. Teacher / Educator
7. Civil Engineer
8. Content Creator / Journalist
9. Product Manager
10. Cybersecurity Analyst
