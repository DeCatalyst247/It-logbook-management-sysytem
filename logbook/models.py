from django.db import models

# Create your models here.
from django.conf import settings
User = settings.AUTH_USER_MODEL


class LogEntry(models.Model):

    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="logs"
    )

    date = models.DateField()

    title = models.CharField(max_length=255)

    description = models.TextField()
    

    evidence = models.FileField(
        upload_to="log_evidence/",
        null=True,
        blank=True
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )
    supervisor_comment = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ["-date"]

        # ⭐️ Prevent duplicate logs same day
        unique_together = ("student", "date")

    def __str__(self):
        return f"{self.student.email} - {self.date}"