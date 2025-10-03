from django.db import models

class Furniture(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    description = models.TextField(verbose_name="Описание")
    image = models.ImageField(upload_to='furniture/', blank=True, verbose_name="Фото")
    
    class Meta:
        verbose_name = "Мебель"
        verbose_name_plural = "Мебель"
    
    def __str__(self):
        return self.name
    
    
class Request(models.Model):
    name = models.CharField("Имя", max_length=100)
    phone = models.CharField("Телефон", max_length=20)
    created_at = models.DateTimeField("Дата заявки", auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.phone})"