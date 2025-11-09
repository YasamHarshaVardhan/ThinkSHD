from django.db import models

class Cuser(models.Model):
    USER_TYPES = [
        ('Ideamaker', 'Ideamaker'),
        ('Invester', 'Invester')
    ]
    
    username = models.CharField(max_length=100, unique=True,default=None)
    user_type = models.CharField(max_length=20, choices=USER_TYPES)
    email = models.EmailField(unique=True)
    address = models.TextField()
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.username


class Idea(models.Model):
    uname = models.ForeignKey('Cuser', on_delete=models.CASCADE,default=None)
    name = models.CharField(max_length=255)
    domain = models.CharField(max_length=255)
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    overview = models.TextField()
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Like(models.Model):
    uname = models.ForeignKey('Cuser', on_delete=models.CASCADE, default=None)
    iname = models.ForeignKey('Idea', on_delete=models.CASCADE, default=None)

    def __str__(self):
        return f"{self.uname.username} liked {self.iname.name}"
