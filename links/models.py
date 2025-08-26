from django.db import models
import uuid
from django.utils import slugify
# Create your models here.
class Link(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name=models.CharField(max_length=64, unique=True)
    url = models.URLField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True )
    views = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.name} + {self.views}"

    def view(self):
        self.views += 1
        self.save()


    def save(selfs, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        return super().save(*args, **kwargs)