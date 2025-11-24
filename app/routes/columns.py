from flask import Blueprint, jsonify, request
from ..extensions import db
from ..models import Column

bp = Blueprint('columns', __name__)

@bp.route('/', methods=['GET'])
def list_columns():
    cols = Column.query.order_by(Column.position.asc()).all()
    return jsonify([c.to_dict() for c in cols])

@bp.route('/', methods=['POST'])
def create_column():
    data = request.get_json() or {}
    title = data.get('title')
    color = data.get('color')
    if not title:
        return jsonify({"error": "title is required"}), 400
    col = Column(title=title, color=color, position=(data.get('position') or 0))
    db.session.add(col)
    db.session.commit()
    return jsonify(col.to_dict()), 201

@bp.route('/<int:col_id>', methods=['PUT'])
def update_column(col_id):
    col = Column.query.get_or_404(col_id)
    data = request.get_json() or {}
    col.title = data.get('title', col.title)
    col.color = data.get('color', col.color)
    db.session.commit()
    return jsonify(col.to_dict())

@bp.route('/<int:col_id>', methods=['DELETE'])
def delete_column(col_id):
    col = Column.query.get_or_404(col_id)
    db.session.delete(col)
    db.session.commit()
    return jsonify({}), 204
