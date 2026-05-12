from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models



class User(AbstractUser):

    ROLE_CHOICES = (
        ('student', 'Student'),
        ('supervisor', 'Supervisor'),
        ('admin', 'Admin'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']


@property
def is_student(self):
    return self.role == "student"

@property
def is_supervisor(self):
    return self.role == "supervisor"

@property
def is_admin(self):
    return self.role == "admin"

    def __str__(self):
        return self.email