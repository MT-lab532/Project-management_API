from django.db import models

# Create your models here.
# Create your models here.
class Client(models.Model):
    name = models.CharField(max_length=50, verbose_name="Client Name")
    email = models.EmailField()
    is_organization = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name