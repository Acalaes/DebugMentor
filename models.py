from app import db
from flask_login import UserMixin
from datetime import datetime

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    is_technician = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    bugs = db.relationship('Bug', backref='user', lazy=True, cascade='all, delete-orphan', foreign_keys='Bug.user_id')
    assigned_bugs = db.relationship('Bug', backref='technician', lazy=True, foreign_keys='Bug.technician_id')
    comments = db.relationship('Comment', backref='author', lazy=True, cascade='all, delete-orphan')

class Bug(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    url = db.Column(db.String(500))
    priority = db.Column(db.String(20), default='normal', nullable=False)  # baixa, normal, alta, urgente
    status = db.Column(db.String(30), default='novo', nullable=False)  # novo, em_analise, resolvido
    is_resolved = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Foreign keys
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    technician_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # Relationship with comments
    comments = db.relationship('Comment', backref='bug', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Bug {self.title}>'

class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Foreign keys
    bug_id = db.Column(db.Integer, db.ForeignKey('bug.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    
    def __repr__(self):
        return f'<Comment on Bug {self.bug_id}>'
