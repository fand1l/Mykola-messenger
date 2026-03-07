from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    public_key = models.BinaryField(blank=True, null=True)


class Profile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='profile')

    display_name = models.CharField(max_length=64, blank=True, null=True)
    display_emoji = models.CharField(max_length=64, blank=True, null=True)

    mobile_number = models.CharField(max_length=15, unique=True)

    birthday_date = models.DateField(blank=True, null=True)

    bio = models.TextField(max_length=512, blank=True)
    avatar = models.ImageField(upload_to="profile_pics", blank=True, null=True)

    status = models.CharField(max_length=32, blank=True, null=True)
    verified = models.BooleanField(default=False)

    last_seen = models.DateTimeField(auto_now_add=True)

    contacts = models.ManyToManyField(CustomUser, symmetrical=False, blank=True, related_name='added_to_contacts_by')


class UserSettings(models.Model):
    class VisibilityChoices(models.TextChoices):
        NOBODY = 'nobody', 'Nobody'
        CONTACTS = 'contacts', 'My Contacts'
        EVERYBODY = 'everybody', 'Everybody'

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='settings')

    mobile_number_visibility = models.CharField(
        max_length=16,
        choices=VisibilityChoices.choices,
        default=VisibilityChoices.EVERYBODY
    )

    display_name_and_emoji_visibility = models.CharField(
        max_length=16,
        choices=VisibilityChoices.choices,
        default=VisibilityChoices.EVERYBODY
    )

    avatar_visibility = models.CharField(
        max_length=16,
        choices=VisibilityChoices.choices,
        default=VisibilityChoices.EVERYBODY
    )

    birthday_date_visibility = models.CharField(
        max_length=16,
        choices=VisibilityChoices.choices,
        default=VisibilityChoices.EVERYBODY
    )

    last_seen_visibility = models.CharField(
        max_length=16,
        choices=VisibilityChoices.choices,
        default=VisibilityChoices.EVERYBODY
    )


    global_notifications = models.BooleanField(default=True)

    blocked_users = models.ManyToManyField(CustomUser, blank=True, related_name='blocked_by')


