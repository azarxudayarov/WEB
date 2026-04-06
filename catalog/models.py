from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Məhsulun adı")
    description = models.TextField(verbose_name="Təsvir")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Qiymət")

    def __str__(self):
        return self.name

class Comment(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='comments')
    user_name = models.CharField(max_length=100, verbose_name="İstifadəçi adı")
    text = models.TextField(verbose_name="Şərh")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaradılma tarixi")

    def __str__(self):
        return f"{self.user_name} - {self.product.name}"
