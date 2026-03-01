from django.db import models

class General(models.Model):
    usdrub = models.DecimalField(max_digits=10, decimal_places=2, help_text="USD/RUB курс", default=90)
    class Meta:
        verbose_name = "Курс валют"

class Machine(models.Model):
    name = models.CharField(max_length=100)
    weight = models.IntegerField(help_text="Вес в кг")
    base_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Базовая цена в $")
    lead_time = models.IntegerField(help_text="Базовый срок поставки в днях")
    transport = models.DecimalField(max_digits=10, decimal_places=2, help_text="Перевозка", default=2.2)
    profit = models.DecimalField(max_digits=10, decimal_places=2, help_text="Прибыль", default=300000)
    risks = models.DecimalField(max_digits=10, decimal_places=2, help_text="Риски", default=1.1)
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Цена для заказчиков в Р", editable=False)
    def save(self, *args, **kwargs):
        general = General.objects.first()
        if general:
            usdrub = general.usdrub
            self.price = ((self.weight * self.transport + self.base_price) * usdrub + self.profit) * self.risks
        super().save(*args, **kwargs)
    def __str__(self):
        return f"{self.name}"
    class Meta:
        ordering = ['name']

class CNCSystem(models.Model):
    name = models.CharField(max_length=100) 
    base_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Цена в $")
    lead_time = models.IntegerField(help_text="Добавочный срок в днях")
    risks = models.DecimalField(max_digits=10, decimal_places=2, help_text="Риски", default=1.4)
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Цена для заказчиков в Р", editable=False)
    machine = models.ForeignKey(Machine, on_delete=models.CASCADE, related_name='cnc_systems')
    def save(self, *args, **kwargs):
        general = General.objects.first()
        if general:
            usdrub = general.usdrub
            self.price = self.base_price * usdrub * self.risks
        super().save(*args, **kwargs)
    def __str__(self):
        return f"{self.name} (для {self.machine.name}): {self.price} р."
    class Meta:
        ordering = ['machine', 'name']
        unique_together = ['machine', 'name']

class Option(models.Model):
    name = models.CharField(max_length=100)
    base_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Цена в $")
    lead_time = models.IntegerField(help_text="Добавочный срок в днях")
    risks = models.DecimalField(max_digits=10, decimal_places=2, help_text="Риски", default=1.4)
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Цена для заказчиков в Р", editable=False)
    machine = models.ForeignKey(Machine, on_delete=models.CASCADE, related_name='options')
    def save(self, *args, **kwargs):
        general = General.objects.first()
        if general:
            usdrub = general.usdrub
            self.price = self.base_price * usdrub * self.risks
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.machine.name}): {self.price} р."
    class Meta:
        ordering = ['machine', 'name']
        unique_together = ['machine', 'name']