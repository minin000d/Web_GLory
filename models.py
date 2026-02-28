from django.db import models
from django.utils import timezone

# Create your models here.
class Services(models.Model):
    name = models.CharField(max_length=50,
                            verbose_name='Введите имя')
    day_and_data = models.CharField(max_length=50,
                                    verbose_name='На какой день нидили и число')
    time = models.FloatField(verbose_name='На какое время')
    procedure = models.CharField(max_length=50,
                                 verbose_name='Какая процедура')
    phone = models.IntegerField(verbose_name='Введите номер телефона')
    publish = models.DateTimeField(default=timezone.now)
    created = models.DateTimeField(auto_now_add=True)
    update = models.DateTimeField(auto_now=True)

    objects = models.Manager()
    DoesNotExist = models.Manager


    class Meta:
        ordering = ['-publish']
        indexes =[
            models.Index(fields=['-publish']),
        ]

    def __str__(self):
        return self.name