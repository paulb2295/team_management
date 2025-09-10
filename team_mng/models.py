from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=50)
    position = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} | {self.position}"


class Task(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(max_length=200)
    done = models.BooleanField(default=False)
    profile = models.ForeignKey(Profile, on_delete=models.DO_NOTHING, related_name="tasks")

    def __str__(self):
        return f"{self.name} | Done: {self.done}"
