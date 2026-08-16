from django.db import models
from django.db import models

class Profile(models.Model):
    title = models.CharField("Заголовок", max_length=100)
    bio = models.CharField("Подзаголовок", max_length=200)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.title

class Link(models.Model):
    profile = models.ForeignKey(Profile, related_name='links', on_delete=models.CASCADE)
    title = models.CharField("Основной текст", max_length=100)
    subtitle = models.CharField("Подтекст", max_length=150, blank=True)
    url = models.CharField("Ссылка")
    icon_code = models.CharField(
        "Класс иконки FontAwesome",
        max_length=50,
        default="fa-solid fa-location-dot",
        help_text="Примеры: 'fa-solid fa-location-dot', 'fa-paper-plane', 'fa-phone'"
    )
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
# Create your models here.
