from rest_framework.decorators import api_view

from rest_framework.response import Response

from .models import Account, Budget, Bill

from .serializers import (
    AccountSerializer,
    BudgetSerializer,
    BillSerializer
)


# ADD ACCOUNT

@api_view(['GET', 'POST'])
def account_api(request):

    if request.method == 'GET':

        accounts = Account.objects.all()

        serializer = AccountSerializer(
            accounts,
            many=True
        )

        return Response(serializer.data)

    elif request.method == 'POST':

        serializer = AccountSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)


# ADD BUDGET

@api_view(['GET', 'POST'])
def budget_api(request):

    if request.method == 'GET':

        budgets = Budget.objects.all()

        serializer = BudgetSerializer(
            budgets,
            many=True
        )

        return Response(serializer.data)

    elif request.method == 'POST':

        serializer = BudgetSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)


# ADD BILL

@api_view(['GET', 'POST'])
def bill_api(request):

    if request.method == 'GET':

        bills = Bill.objects.all()

        serializer = BillSerializer(
            bills,
            many=True
        )

        return Response(serializer.data)

    elif request.method == 'POST':

        serializer = BillSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)