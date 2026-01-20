from django.db import models
from django.contrib.auth.models import User


from django.db import models
from django.contrib.auth.models import User


class PetType(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Pet(models.Model):
    name = models.CharField(max_length=100)
    age = models.CharField(max_length=50, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pets')
    pet_type = models.ForeignKey(PetType, on_delete=models.SET_NULL, null=True, related_name='pets')

    def __str__(self):
        return f"{self.name} ({self.pet_type.name})"

class Task(models.Model):
    name = models.CharField(max_length=200)
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='tasks')
    time = models.TimeField(blank=True, null=True)
    date = models.DateField(blank=True, null=True)  # bago
    notes = models.TextField(blank=True, null=True)  # bago
    completed = models.BooleanField(default=False)

    def __str__(self):
        status = "✅" if self.completed else "❌"
        return f"{self.name} {status} for {self.pet.name}"



class CareTip(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    pet_type = models.ForeignKey(PetType, on_delete=models.CASCADE, related_name='care_tips')

    def __str__(self):
        return f"{self.title} ({self.pet_type.name})"


class Feedback(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='feedbacks'
    )
    pet = models.ForeignKey(
        Pet,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='feedbacks'
    )
    content = models.TextField()
class ServiceBooking(models.Model):
    SERVICE_CHOICES = [
        ('pet-walking', 'Pet Walking'),
        ('pet-training', 'Pet Training'),
        ('pet-grooming', 'Pet Grooming'),
        ('veterinary', 'Veterinary'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='bookings')
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES)
    date = models.DateField()
    time = models.TimeField()
    notes = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_service_display()} - {self.pet.name} ({self.status})"

class Notification(models.Model):
        user = models.ForeignKey(
            User,
            on_delete=models.CASCADE,
            related_name='notifications'
        )
        message = models.CharField(max_length=255)
        is_read = models.BooleanField(default=False)
        created_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return f"Notification for {self.user.username} - {'Read' if self.is_read else 'Unread'}"
