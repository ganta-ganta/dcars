# Go Panda Cars — Django + Firebase

Live: https://gopandacars.in/ (domain kept, `CNAME` unchanged)
- `index.html` booking, `login.html` / `register.html` Firebase Auth,
  `profile.html` customer dashboard (My Bookings), `admin.html` admin dashboard
  (admin@gopandacars.in only), `pay.html` payment.
- Firebase project: `gopandacars-7085f` (config already in the HTML pages).
- Deploy `firestore.rules` in Firebase Console → Firestore → Rules.

## Django backend (`backend/`)
GitHub Pages cannot run Django, so deploy `backend/` to Render / Railway /
PythonAnywhere and point `api.gopandacars.in` at it. It provides Django auth,
customer dashboard, booking flow, Django Admin, and optional Firestore sync
via Firebase Admin SDK (`backend/cars/firebase.py`, env in `backend/.env.example`).

```bash
cd backend && pip install -r requirements.txt
python manage.py migrate && python manage.py createsuperuser
python manage.py runserver
```
