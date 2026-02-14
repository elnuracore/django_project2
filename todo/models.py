from django.db import models

class ToDo(models.Model):
    description = models.CharField(max_length=300, verbose_name="Enter your todo")
    text = models.TextField(verbose_name="Enter your plan", blank=True, null = True)
    STATUS = (
        ("✅", "✅"),
        ("❌", "❌")
    )
    task_status = models.CharField(max_length=300, verbose_name="Enter your status",choices=STATUS, default="❌")
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return self.description

    class Meta:
        verbose_name = "Task"
        verbose_name_plural = "Tasks"

