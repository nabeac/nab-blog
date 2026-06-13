from django.db import models
from django.core.files.storage import default_storage

# Create your models here.

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def default_config():
    with open(
        BASE_DIR / "defaults" / "oxin-theme.json",
        encoding="utf-8"
    ) as f:
        return json.load(f)

class Theme(models.Model):
    block = models.JSONField(default=default_config)

    class Meta:
        verbose_name = "تم"
        verbose_name_plural = "تم ها"
    
    def save(self, *args, **kwargs):
        # اطمینان از اینکه فقط یک رکورد وجود دارد
        if not self.pk and Theme.objects.exists():
            # اگر رکورد قبلی وجود دارد، آن را آپدیت کن
            old_theme = Theme.objects.first()
            self.pk = old_theme.pk  # ID قبلی را بگیر
        else:
            self.pk = 1  # برای اولین بار
        
        super().save(*args, **kwargs)
    
    @classmethod
    def get_instance(cls):
        obj, created = cls.objects.get(id=1)
        return obj
        