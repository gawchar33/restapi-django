from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Plan
from .serializers import PlanSerializer


class PlanListCreateAPIView(APIView):

    # GET → list all plans
    def get(self, request):
        plans = Plan.objects.all()
        serializer = PlanSerializer(plans, many=True)
        return Response(serializer.data)

    # POST → create plan
    def post(self, request):
        serializer = PlanSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # PUT → update plan (id from body)
    def put(self, request):
        plan_id = request.data.get("id")

        if not plan_id:
            return Response(
                {"error": "id is required for update"},
                status=status.HTTP_400_BAD_REQUEST
            )

        plan = get_object_or_404(Plan, id=plan_id)
        serializer = PlanSerializer(
            plan, data=request.data, partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE → delete plan (id from body)
    def delete(self, request):
        plan_id = request.data.get("id")

        if not plan_id:
            return Response(
                {"error": "id is required for delete"},
                status=status.HTTP_400_BAD_REQUEST
            )

        plan = get_object_or_404(Plan, id=plan_id)
        plan.delete()

        return Response(
            {"message": "Plan deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )
