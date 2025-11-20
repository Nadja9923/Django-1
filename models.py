from django.db import models
from employees.models import Employee
from os
from django.conf import settings

settings.configure()

class Workplace(models.Model):
    table_number = models.PositiveIntegerFild(verbose_name="Номер стола")
    additional_info = models.TextField(blank=True, verbose_name="Дополнительная информация")
    employee = models.s(Employee, on_delete=models.SET_NULL, null=True, blank=True, related_name='workplace_assignment', verbose_name="Сотрудник")
    def __str__(self):
        return f"Рабочее место №{self.table_number}"

class Meta:
    verbose_name = "Рабочее место"
    verbose_name_plural = "Рабочие места"