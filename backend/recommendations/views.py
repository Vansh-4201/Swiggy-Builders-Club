from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import UserInteraction
from .serializers import UserInteractionSerializer


class UserInteractionView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = UserInteractionSerializer(
            data=request.data
        )

        if serializer.is_valid():

            interaction = serializer.save(
                user=request.user
            )

            return Response(
                {
                    "message": "Interaction recorded successfully",
                    "interaction": UserInteractionSerializer(
                        interaction
                    ).data,
                },
                status=status.HTTP_201_CREATED,
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )

    def get(self, request):

        interactions = UserInteraction.objects.filter(
            user=request.user
        ).order_by("-created_at")

        serializer = UserInteractionSerializer(
            interactions,
            many=True
        )

        return Response(
            serializer.data
        )