from django.db import models
from django.utils import timezone


class Author(models.Model):
    id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=55)
    last_name = models.CharField(max_length=55)
    other_names = models.CharField(max_length=155,null=True, blank=True)
    email = models.EmailField(unique=True)
    phone_number = models.JSONField()
    image = models.ImageField(upload_to="author_image")
    about = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null=True, blank=True)


    def save(self, *args, **kwargs):
        if self.id:
            self.updated_at = timezone.now()
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-created_at', '-updated_at']
  