from django.urls import path

from .views import (
    account_api,
    budget_api,
    bill_api
)

urlpatterns = [

    path(
        'accounts/',
        account_api
    ),

    path(
        'budgets/',
        budget_api
    ),

    path(
        'bills/',
        bill_api
    ),
]