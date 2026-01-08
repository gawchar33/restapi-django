from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Customer
from .serializers import CustomerSerializer


class CustomerListCreateAPIView(APIView):

    # GET → list all
    def get(self, request):
        customers = Customer.objects.all()
        serializer = CustomerSerializer(customers, many=True)
        return Response(serializer.data)

    # POST → create
    def post(self, request):
        serializer = CustomerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # PUT → update (id from body)
    def put(self, request):
        customer_id = request.data.get("id")

        if not customer_id:
            return Response(
                {"error": "id is required for update"},
                status=status.HTTP_400_BAD_REQUEST
            )

        customer = get_object_or_404(Customer, id=customer_id)
        serializer = CustomerSerializer(
            customer, data=request.data, partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE → delete (id from body)
    def delete(self, request):
        customer_id = request.data.get("id")

        if not customer_id:
            return Response(
                {"error": "id is required for delete"},
                status=status.HTTP_400_BAD_REQUEST
            )

        customer = get_object_or_404(Customer, id=customer_id)
        customer.delete()

        return Response(
            {"message": "Customer deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )


