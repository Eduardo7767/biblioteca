from django.db import models

# Create your models here.
class Usuario(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=64)

    def __str__(self) -> str:
        return self.name