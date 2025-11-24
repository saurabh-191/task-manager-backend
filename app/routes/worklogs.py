from flask import Blueprint, jsonify, request
from ..extensions import db
from ..models import Task, Worklog

bp = Blueprint('worklogs', __name__)

@bp.route('/<int:task_id>/worklogs', methods=['GET'])
def list_worklogs(task_id):
    Task.query.get_or_404(task_id)
    w = Worklog.query.filter_by(task_id=task_id).order_by(Worklog.date.desc()).all()
    return jsonify([x.to_dict() for x in w])

@bp.route('/<int:task_id>/worklogs', methods=['POST'])
def add_worklog(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json() or {}
    author = data.get('author', 'You')
    hours = data.get('hours')
    description = data.get('description')
    if hours is None:
        return jsonify({"error": "hours is required"}), 400
    w = Worklog(author=author, hours=float(hours), description=description, task_id=task.id)
    db.session.add(w)
    db.session.commit()
    return jsonify(w.to_dict()), 201
