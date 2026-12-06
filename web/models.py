from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from web.extensions import db


class User(db.Model, UserMixin):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    stats = db.relationship('UserStats', backref='user', uselist=False, cascade="all, delete-orphan")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'


class UserStats(db.Model):
    __tablename__ = 'user_stats'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    math_best = db.Column(db.Integer, default=0)
    wpm_best = db.Column(db.Integer, default=0)
    streak = db.Column(db.Integer, default=0)
    sessions = db.Column(db.Integer, default=0)
    last_date = db.Column(db.String(20), default="")
    habit_days = db.Column(db.JSON, default=list)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'math_best': self.math_best,
            'wpm_best': self.wpm_best,
            'streak': self.streak,
            'sessions': self.sessions,
            'last_date': self.last_date,
            'habit_days': self.habit_days or []
        }

    def __repr__(self):
        return f'<UserStats user_id={self.user_id}>'
