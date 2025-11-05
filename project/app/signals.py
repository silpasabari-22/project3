from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Task

class TaskSignalHandler:
    @staticmethod
    @receiver(post_save,sender=Task)
    def log_task_saved(sender,instance,created,**kwargs):
        raw = kwargs.get('raw',False)
        if raw:
            print(f"Skipped raw load for : {instance.name}")
            return
        
        action = "created" if created else "updated"
        print(f"Task {action}:{instance.name}")