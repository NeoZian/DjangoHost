from django.db import models
from django.urls import reverse
class SalesData(models.Model):
    region = models.CharField(max_length=100)
    revenue = models.DecimalField(max_digits=10, decimal_places=2)
    date_recorded = models.DateField(auto_now_add=True)
    def __str__(self): return f'{self.region} - ${self.revenue}'
    def get_absolute_url(self): return reverse('data-list')
