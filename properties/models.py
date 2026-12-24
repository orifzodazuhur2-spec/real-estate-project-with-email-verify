from django.conf import settings
from django.db import models


class Property(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    rooms = models.IntegerField()
    area = models.IntegerField()
    image = models.ImageField(upload_to='properties/')
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='properties')

    def __str__(self):
        return self.title
