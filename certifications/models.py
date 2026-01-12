from django.db import models

class Certification(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pendiente'
        APPROVED = 'APPROVED', 'Aprobado'
        REJECTED = 'REJECTED', 'Rechazado'

    provider = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='certifications')
    level = models.CharField(max_length=20) # Verde, Amarillo, etc.
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    documentation_url = models.URLField()
    valid_until = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.level} - {self.provider.email}"