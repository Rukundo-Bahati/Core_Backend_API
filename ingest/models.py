from django.db import models

# Create your models here.

class Agent(models.Model):
    agent_id = models.CharField(max_length=255, unique=True)
    hostname = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.agent_id

class SystemSnapshot(models.Model):
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE, related_name='snapshots')
    timestamp = models.DateTimeField(auto_now_add=True)
    data = models.JSONField()

    def __str__(self):
        return f"Snapshot for {self.agent.agent_id} at {self.timestamp}"