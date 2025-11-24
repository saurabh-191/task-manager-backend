from flask import Blueprint, jsonify, request
from ..extensions import db
from ..models import Task, Comment

bp = Blueprint('comments', __name__)

@bp.route('/<int:task_id>/comments', methods=['GET'])
def list_comments(task_id):
    Task.query.get_or_404(task_id)
    comments = Comment.query.filter_by(task_id=task_id).order_by(Comment.created_at.desc()).all()
    return jsonify([c.to_dict() for c in comments])
