from django.db import models

# Create your models here.
class CompanyInfo(models.Model):
    name = models.CharField(max_length=100, verbose_name = "Название")
    about = models.TextField(verbose_name="Описание")
    phone = models.IntegerField(verbose_name="Номер телефона") 
    email = models.EmailField(verbose_name="Электронная почта") 
    address = models.CharField(max_length=150, verbose_name="Адрес")
    working_hours = models.IntegerField(verbose_name="Часы работы")

    class Meta:
        verbose_name = "Информация компании"
        verbose_name_plural = "Информации компаний"

class MyInfo(models.Model):
    name = models.CharField(max_length=50, verbose_name="имя пользователя")
    photo = models.FileField(upload_to="photo", verbose_name="фото")
    profession = models.CharField(max_length=200, verbose_name="профессия")
    age = models.IntegerField(verbose_name="возраст")

    class Meta:
        verbose_name = "Личная информация"
        verbose_name_plural = "Личные информации"