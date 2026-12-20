from django.db import models


class Transaction(models.Model):
    TYPES = [("income", "Income"), ("expense", "Expense")]
    CURRENCIES = [("BWP", "Botswana Pula"), ("MZN", "Mozambican Metical")]

    date = models.DateField()
    type = models.CharField(max_length=7, choices=TYPES)
    description = models.CharField(max_length=200, blank=True)
    category = models.CharField(max_length=50, default="Other")
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=3, choices=CURRENCIES)

    def __str__(self):
        return f"{self.date} {self.currency} {self.amount} {self.description}"
