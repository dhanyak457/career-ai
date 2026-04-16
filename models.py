from database import db
from datetime import datetime
import json
from werkzeug.security import generate_password_hash, check_password_hash


class User(db.Model):
    __tablename__ = "users"
    id           = db.Column(db.Integer, primary_key=True)
    name         = db.Column(db.String(100), nullable=False)
    email        = db.Column(db.String(150), unique=True, nullable=False)
    password_hash= db.Column(db.String(256))
    education    = db.Column(db.String(100))   # "10th","12th","UG","PG"
    current_skills = db.Column(db.Text, default="[]")  # JSON list
    interests    = db.Column(db.Text, default="[]")
    created_at   = db.Column(db.DateTime, default=datetime.utcnow)
    results      = db.relationship("QuizResult",  backref="user", lazy=True)
    bookmarks    = db.relationship("Bookmark",     backref="user", lazy=True)
    skill_logs   = db.relationship("SkillProgress",backref="user", lazy=True)

    def set_password(self, pw): self.password_hash = generate_password_hash(pw)
    def check_password(self, pw): return check_password_hash(self.password_hash or "", pw)

    def to_dict(self):
        return {
            "id": self.id, "name": self.name, "email": self.email,
            "education": self.education,
            "current_skills": json.loads(self.current_skills or "[]"),
            "interests": json.loads(self.interests or "[]"),
            "created_at": self.created_at.isoformat(),
        }


class Career(db.Model):
    __tablename__ = "careers"
    id           = db.Column(db.Integer, primary_key=True)
    name         = db.Column(db.String(100), unique=True, nullable=False)
    icon         = db.Column(db.String(10))
    category     = db.Column(db.String(50))
    description  = db.Column(db.Text)
    salary_range = db.Column(db.String(50))
    salary_min   = db.Column(db.Integer, default=0)
    salary_max   = db.Column(db.Integer, default=0)
    job_growth   = db.Column(db.String(30))
    demand_level = db.Column(db.String(30))
    work_type    = db.Column(db.String(50))   # Remote/Hybrid/Office
    degree_needed= db.Column(db.String(80))
    avg_years_exp= db.Column(db.Integer, default=2)
    tags         = db.Column(db.Text, default="[]")
    skills       = db.Column(db.Text, default="[]")
    roadmap      = db.Column(db.Text, default="[]")
    courses      = db.Column(db.Text, default="[]")
    top_companies= db.Column(db.Text, default="[]")
    resume_tips  = db.Column(db.Text, default="[]")
    interview_tips = db.Column(db.Text, default="[]")
    related_careers = db.Column(db.Text, default="[]")

    def to_dict(self):
        return {
            "id": self.id, "name": self.name, "icon": self.icon,
            "category": self.category, "description": self.description,
            "salary_range": self.salary_range,
            "salary_min": self.salary_min, "salary_max": self.salary_max,
            "job_growth": self.job_growth, "demand_level": self.demand_level,
            "work_type": self.work_type, "degree_needed": self.degree_needed,
            "avg_years_exp": self.avg_years_exp,
            "tags": json.loads(self.tags or "[]"),
            "skills": json.loads(self.skills or "[]"),
            "roadmap": json.loads(self.roadmap or "[]"),
            "courses": json.loads(self.courses or "[]"),
            "top_companies": json.loads(self.top_companies or "[]"),
            "resume_tips": json.loads(self.resume_tips or "[]"),
            "interview_tips": json.loads(self.interview_tips or "[]"),
            "related_careers": json.loads(self.related_careers or "[]"),
        }


class QuizResult(db.Model):
    __tablename__ = "quiz_results"
    id           = db.Column(db.Integer, primary_key=True)
    user_id      = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    answers      = db.Column(db.Text, nullable=False)
    top_career   = db.Column(db.String(100))
    match_score  = db.Column(db.Float)
    all_matches  = db.Column(db.Text)
    skill_gaps   = db.Column(db.Text, default="[]")
    created_at   = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id, "user_id": self.user_id,
            "answers": json.loads(self.answers or "{}"),
            "top_career": self.top_career,
            "match_score": self.match_score,
            "all_matches": json.loads(self.all_matches or "[]"),
            "skill_gaps": json.loads(self.skill_gaps or "[]"),
            "created_at": self.created_at.isoformat(),
        }


class Mentor(db.Model):
    __tablename__ = "mentors"
    id           = db.Column(db.Integer, primary_key=True)
    name         = db.Column(db.String(100), nullable=False)
    title        = db.Column(db.String(120))
    company      = db.Column(db.String(100))
    career_field = db.Column(db.String(100))
    experience_years = db.Column(db.Integer)
    bio          = db.Column(db.Text)
    skills       = db.Column(db.Text, default="[]")
    linkedin_url = db.Column(db.String(200))
    avatar_initials = db.Column(db.String(4))
    avatar_color = db.Column(db.String(20))
    rating       = db.Column(db.Float, default=4.5)
    sessions_done= db.Column(db.Integer, default=0)
    availability = db.Column(db.String(50))

    def to_dict(self):
        return {
            "id": self.id, "name": self.name, "title": self.title,
            "company": self.company, "career_field": self.career_field,
            "experience_years": self.experience_years, "bio": self.bio,
            "skills": json.loads(self.skills or "[]"),
            "linkedin_url": self.linkedin_url,
            "avatar_initials": self.avatar_initials,
            "avatar_color": self.avatar_color,
            "rating": self.rating,
            "sessions_done": self.sessions_done,
            "availability": self.availability,
        }


class Bookmark(db.Model):
    __tablename__ = "bookmarks"
    id         = db.Column(db.Integer, primary_key=True)
    user_id    = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    career_id  = db.Column(db.Integer, db.ForeignKey("careers.id"), nullable=False)
    notes      = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    career     = db.relationship("Career", backref="bookmarks")

    def to_dict(self):
        return {
            "id": self.id, "user_id": self.user_id,
            "career_id": self.career_id,
            "career": self.career.to_dict() if self.career else None,
            "notes": self.notes,
            "created_at": self.created_at.isoformat(),
        }


class SkillProgress(db.Model):
    __tablename__ = "skill_progress"
    id         = db.Column(db.Integer, primary_key=True)
    user_id    = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    skill_name = db.Column(db.String(100), nullable=False)
    level      = db.Column(db.Integer, default=0)   # 0-100
    target_career = db.Column(db.String(100))
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id, "user_id": self.user_id,
            "skill_name": self.skill_name, "level": self.level,
            "target_career": self.target_career,
            "updated_at": self.updated_at.isoformat(),
        }
