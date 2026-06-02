from django.db import models


# ACCOUNT

class Account(models.Model):

    account_type = models.CharField(max_length=100)

    holder_name = models.CharField(max_length=100)

    account_number = models.CharField(max_length=100)

    provider = models.CharField(max_length=100)

    balance = models.FloatField()

    def __str__(self):

        return self.holder_name


# BUDGET

class Budget(models.Model):

    category = models.CharField(max_length=100)

    amount = models.FloatField()

    start_date = models.DateField()

    end_date = models.DateField()

    alert = models.CharField(max_length=100)

    def __str__(self):

        return self.category


# BILL

class Bill(models.Model):

    bill_name = models.CharField(max_length=100)

    customer_id = models.CharField(max_length=100)

    holder_name = models.CharField(max_length=100)

    due_date = models.CharField(max_length=100)

    amount = models.FloatField()

    def __str__(self):

        return self.bill_name