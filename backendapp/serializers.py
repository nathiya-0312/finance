from rest_framework import serializers

from .models import Account, Budget, Bill


class AccountSerializer(serializers.ModelSerializer):

    class Meta:

        model = Account

        fields = '__all__'


class BudgetSerializer(serializers.ModelSerializer):

    class Meta:

        model = Budget

        fields = '__all__'


class BillSerializer(serializers.ModelSerializer):

    class Meta:

        model = Bill

        fields = '__all__'