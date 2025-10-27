import pytest
from .models import Task, Comment

def test_add_comment(client, db):
    """
    GIVEN a Task model
    WHEN a POST request is made to /api/tasks/<task_id>/comments
    THEN a new Comment should be created
    """
    # Setup: Create a task to comment on
    task = Task(title="Test Task")
    db.session.add(task)
    db.session.commit()

    # Action: Post a new comment
    response = client.post(
        f'/api/tasks/{task.id}/comments',
        json={'content': 'This is a test comment'}
    )

    # Assert
    assert response.status_code == 201
    assert response.json['content'] == 'This is a test comment'
    assert response.json['task_id'] == task.id

def test_delete_comment(client, db):
    """
    GIVEN a Task and an associated Comment
    WHEN a DELETE request is made to /api/comments/<comment_id>
    THEN the Comment should be deleted
    """
    
    task = Task(title="Task to delete from")
    comment = Comment(content="Delete me", task=task)
    db.session.add_all([task, comment])
    db.session.commit()
    
    comment_id = comment.id

   
    response = client.delete(f'/api/comments/{comment_id}')


    assert response.status_code == 200
    assert response.json['message'] == 'Comment deleted successfully'
    
   
    deleted_comment = Comment.query.get(comment_id)
    assert deleted_comment is None