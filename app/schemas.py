from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from .models import Task, Column, Comment, Worklog

class ColumnSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Column
        load_instance = True

class TaskSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Task
        load_instance = True

class CommentSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Comment
        load_instance = True

class WorklogSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Worklog
        load_instance = True
