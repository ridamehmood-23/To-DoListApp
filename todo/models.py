from django.db import models

class Task(models.Model):
    name = models.CharField(max_length=50)
    state = models.BooleanField(default=False)  # False = incomplete, True = complete

    def __str__(self):
        return self.name
