from rest_framework import serializers
from .models import Customer


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer          # ✅ model (not module)
        fields = '__all__'        # ✅ include all fields
