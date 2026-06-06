from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

# Create your models here.

class User(AbstractUser):
    email = models.EmailField(unique=True, verbose_name="ایمیل", blank=True, null=True)
    is_author = models.BooleanField(default=False , verbose_name="وضعیت نویسندگی")
    special_user = models.DateTimeField(default=timezone.now, verbose_name="کاربر ویژه تا")
    profile_image = models.ImageField(
    upload_to='profiles/',
    default='profiles/logo1.jpg',
    blank=True,
    null=True
    )
    bio = models.TextField(
        "درباره نویسنده",
        blank=True,
        null=True,
        # verbose_name='درباره نویسنده'
    )

    title = models.CharField(
        "عنوان / صفت",
        max_length=100,
        blank=True,
        null=True,
        # verbose_name="عنوان یا صفت"
    )

    twitter = models.URLField(
        "Twitter",
        blank=True,
        null=True
    )

    instagram = models.URLField(
        "Instagram",
        blank=True,
        null=True
    )

    linkedin = models.URLField(
        "LinkedIn",
        blank=True,
        null=True
    )

    # email = models.EmailField(
    #     "email",
    #     blank=True,
    #     null=True
    # )
    def is_special_user(self):
        if self.special_user > timezone.now():
            return True
        else:
            return False
    is_special_user.boolean = True
    is_special_user.short_description = "وضعیت کاربر ویژه"