from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import DeviceToken
from .utils import send_notification_to_user

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def save_token(request):
    token = request.data.get("token")

    if not token:
        return Response({"error": "No token"}, status=400)

    DeviceToken.objects.update_or_create(
        user=request.user,
        token=token
    )

    return Response({"status": "saved"})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def test_notification(request):
    print(f"[DEBUG] Sending notification for user: {request.user}")

    send_notification_to_user(
        request.user,
        "Test",
        "Hello from Django"
    )

    return Response({"status": "sent"})