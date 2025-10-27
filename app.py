from flask import request, jsonify
from . import app, db
from .models import Task, Comment


@app.route('/api/tasks/<int:task_id>/comments', methods=['POST'])
def add_comment(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json()

    if not data or 'content' not in data:
        return jsonify({"error": "Missing 'content' in request"}), 400

    new_comment = Comment(content=data['content'], task=task)
    db.session.add(new_comment)
    db.session.commit()
    
    return jsonify(new_comment.to_dict()), 201

@app.route('/api/tasks/<int:task_id>/comments', methods=['GET'])
def get_comments_for_task(task_id):
    task = Task.query.get_or_404(task_id)
    comments = [comment.to_dict() for comment in task.comments]
    return jsonify(comments), 200

@app.route('/api/comments/<int:comment_id>', methods=['PUT'])
def update_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    data = request.get_json()

    comment.content = data.get('content', comment.content)
    db.session.commit()
    
    return jsonify(comment.to_dict()), 200

@app.route('/api/comments/<int:comment_id>', methods=['DELETE'])
def delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    
    db.session.delete(comment)
    db.session.commit()
    
    return jsonify({"message": "Comment deleted successfully"}), 200