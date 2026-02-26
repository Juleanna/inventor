from django.db import models

class Equipment(models.Model):
    CATEGORY_CHOICES = [
        ('PC', 'Компьютер'),
        ('SRV', 'Сервер'),
        ('PRN', 'Принтер'),
        ('OTH', 'Другое'),
    ]
    
    name = models.CharField(max_length=255, verbose_name="Название оборудования")
    category = models.CharField(max_length=3, choices=CATEGORY_CHOICES, verbose_name="Категория")
    serial_number = models.CharField(max_length=255, unique=True, verbose_name="Серийный номер")
    purchase_date = models.DateField(null=True, blank=True, verbose_name="Дата покупки")
    location = models.CharField(max_length=255, verbose_name="Местоположение")
    status = models.CharField(max_length=255, default="В эксплуатации", verbose_name="Состояние")
    last_maintenance_date = models.DateField(null=True, blank=True, verbose_name="Дата последнего обслуживания")

    def __str__(self):
        return f"{self.name} ({self.serial_number})"
