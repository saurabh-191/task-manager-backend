from .extensions import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {"id": self.id, "username": self.username}

class Column(db.Model):
    __tablename__ = 'columns'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    color = db.Column(db.String(20), nullable=True)
    position = db.Column(db.Integer, default=0)
    tasks = db.relationship('Task', backref='column', lazy=True)

    def to_dict(self):
        return {"id": self.id, "title": self.title, "color": self.color, "position": self.position}

class Task(db.Model):
    __tablename__ = 'tasks'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(80), nullable=True)
    type = db.Column(db.String(80), nullable=True)
    assignee = db.Column(db.String(10), nullable=True)
    comments_count = db.Column(db.Integer, default=0)
    column_id = db.Column(db.Integer, db.ForeignKey('columns.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    comments = db.relationship('Comment', backref='task', lazy=True)
    worklogs = db.relationship('Worklog', backref='task', lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "type": self.type,
            "assignee": self.assignee,
            "comments": len(self.comments) if self.comments is not None else 0,
            "column_id": self.column_id
        }

class Comment(db.Model):
    __tablename__ = 'comments'
    id = db.Column(db.Integer, primary_key=True)
    author = db.Column(db.String(120), nullable=False)
    body = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.id'))

    def to_dict(self):
        return {"id": self.id, "author": self.author, "body": self.body, "created_at": self.created_at.isoformat()}

class Worklog(db.Model):
    __tablename__ = 'worklogs'
    id = db.Column(db.Integer, primary_key=True)
    author = db.Column(db.String(120), nullable=False)
    hours = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text, nullable=True)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.id'))

    def to_dict(self):
        return {"id": self.id, "author": self.author, "hours": self.hours, "description": self.description, "date": self.date.isoformat()}
