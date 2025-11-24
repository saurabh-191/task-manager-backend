from flask import Blueprint, jsonify, request
from ..extensions import db
from ..models import Task, Column, Comment

bp = Blueprint('tasks', __name__)

@bp.route('/', methods=['GET'])
def list_tasks():
    # Optional: filter by column_id or status
    column_id = request.args.get('column_id')
    if column_id:
        tasks = Task.query.filter_by(column_id=column_id).all()
    else:
        tasks = Task.query.all()
    return jsonify([t.to_dict() for t in tasks])

@bp.route('/', methods=['POST'])
def create_task():
    data = request.get_json() or {}
    title = data.get('title')
    if not title:
        return jsonify({"error": "title is required"}), 400
    task = Task(
        title=title,
        description=data.get('description'),
        status=data.get('status'),
        type=data.get('type'),
        assignee=data.get('assignee'),
        column_id=data.get('column_id')
    )
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201

@bp.route('/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = Task.query.get_or_404(task_id)
    return jsonify(task.to_dict())

@bp.route('/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json() or {}
    task.title = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.status = data.get('status', task.status)
    task.assignee = data.get('assignee', task.assignee)
    task.column_id = data.get('column_id', task.column_id)
    db.session.commit()
    return jsonify(task.to_dict())

@bp.route('/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({}), 204

# Comment creation for a task - mounted on /api/tasks/<id>/comments via blueprint registration
@bp.route('/<int:task_id>/comments', methods=['POST'])
def add_comment(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json() or {}
    author = data.get('author', 'Anonymous')
    body = data.get('body')
    if not body:
        return jsonify({"error": "body is required"}), 400
    c = Comment(author=author, body=body, task_id=task.id)
    db.session.add(c)
    task.comments_count = (task.comments_count or 0) + 1
    db.session.commit()
    return jsonify(c.to_dict()), 201
