"""Optional Firebase Admin SDK sync: mirror bookings to Firestore."""
import json
from django.conf import settings
_app=None
def _db():
 global _app
 try:
  import firebase_admin
  from firebase_admin import credentials,firestore
  if _app is None:
   if settings.FIREBASE_CREDENTIALS_JSON:
    cred=credentials.Certificate(json.loads(settings.FIREBASE_CREDENTIALS_JSON))
   elif settings.FIREBASE_CREDENTIALS_PATH:
    cred=credentials.Certificate(settings.FIREBASE_CREDENTIALS_PATH)
   else:
    return None
   _app=firebase_admin.initialize_app(cred)
  return firestore.client()
 except Exception:
  return None
def sync_booking(booking):
 db=_db()
 if not db: return None
 ref=db.collection("bookings").document(str(booking.pk))
 ref.set({"car":booking.car.name,"email":booking.user.email,"from":str(booking.pickup_date),
  "to":str(booking.return_date),"amount":booking.amount,"status":booking.status},merge=True)
 return ref.id
