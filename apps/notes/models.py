from django.db import models
from django.core.validators import MaxLengthValidator


class Note(models.Model):
    title = models.CharField(max_length=255, help_text='Введите заголовок заметки')
    content = models.TextField(validators=[MaxLengthValidator(100000)], help_text='Введите содержимое заметки')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
    

    def __str__(self):
        return self.title[:50]