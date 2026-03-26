# notifications/utils.py
from firebase_admin import messaging
from .models import DeviceToken

def send_notification_to_user(user, title, body):
    tokens = list(
        DeviceToken.objects.filter(user=user)
        .values_list("token", flat=True)
    )

    print(f"[DEBUG] Tokens found: {tokens}")

    if not tokens:
        print("[DEBUG] No tokens found for user")
        return

    message = messaging.MulticastMessage(
        notification=messaging.Notification(
            title=title,
            body=body,
        ),
        tokens=tokens,
    )

    try:
        response = messaging.send_each_for_multicast(message)

        print("====== FCM RESPONSE ======")
        print(f"Success: {response.success_count}")
        print(f"Failure: {response.failure_count}")

        # Optional: print per-token errors
        for idx, resp in enumerate(response.responses):
            if not resp.success:
                print(f"[ERROR] Token {tokens[idx]} failed: {resp.exception}")

    except Exception as e:
        print("[FCM ERROR]", str(e))