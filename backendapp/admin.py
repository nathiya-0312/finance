from django.contrib import admin

from .models import Account, Budget, Bill


admin.site.register(Account)

admin.site.register(Budget)

admin.site.register(Bill)