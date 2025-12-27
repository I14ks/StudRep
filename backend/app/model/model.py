from django.contrib.auth.models import AbstractUser, PermissionsMixin, Group, Permission
from django.contrib.auth.validators import UnicodeUsernameValidator
from django.db import models


class CustomUser(AbstractUser):
    username = models.CharField(
        max_length=150,
        unique=False,
        validators=[UnicodeUsernameValidator()],
        verbose_name="username",
        help_text="Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.",
        error_messages={
            "unique": "A user with that username already exists.",
        },
    )
    first_name = models.CharField(
        max_length=150,
        unique=False,
        validators=[UnicodeUsernameValidator()],
        verbose_name="first_name",
        help_text="Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.",
        error_messages={
            "unique": "A user with that first_name already exists.",
        },
    )
    email = models.EmailField(
        max_length=254, verbose_name="email address", unique=True, db_index=True
    )
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []
    birthdate = models.DateField()
    phonenumbers = models.CharField(max_length=20)
    groups = models.ManyToManyField(
        Group,
        related_name="customuser_set",
        blank=True,
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name="customuser_set",  # Уникальное related_name для CustomUser
        blank=True,
    )