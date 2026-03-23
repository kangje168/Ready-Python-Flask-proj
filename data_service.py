
import json
from app.models.models import DataTask
from app.extensions import db, redis_client

class DataService:
    @staticmethod
    def create_task(user_id, task_name):
        task = DataTask(user_id=user_id, task_name=task_name)
        db.session.add(task)
        db.session.commit()
        return task

    @staticmethod
    def get_task_status(task_id):
        # Check Redis cache first
        cached_status = redis_client.get(f"task_status:{task_id}")
        if cached_status:
            return json.loads(cached_status)

        task = DataTask.query.get(task_id)
        if not task:
            return None
        
        status_data = {
            "id": task.id,
            "task_name": task.task_name,
            "status": task.status,
            "result": task.result,
            "created_at": task.created_at.isoformat()
        }
        
        # Cache for 60 seconds
        redis_client.setex(f"task_status:{task_id}", 60, json.dumps(status_data))
        return status_data

    @staticmethod
    def list_user_tasks(user_id):
        return DataTask.query.filter_by(user_id=user_id).all()
