# notifications/firebase.py

import firebase_admin
from firebase_admin import credentials
from django.conf import settings
import os

cred_path = os.path.join(
    settings.BASE_DIR,
    "firebase",
    "demofcm-564c1-firebase-adminsdk-fbsvc-05c36e2d3d.json"
)
print("[DEBUG PATH]", cred_path)
if not firebase_admin._apps:
    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)
    print(f"[DEBUG] Firebase initialized: {cred_path}")