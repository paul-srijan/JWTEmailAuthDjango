

### 🛡️ JWTEmailAuth

**JWTEmailAuth** is a secure **Django REST API authentication system** built with **JSON Web Tokens (JWT)**.
It provides **user registration, email verification, and login** workflows using **JWT-based verification links**, ensuring both strong security and a smooth user experience.

---


### 🚀 Features

* 🔐 **JWT Authentication** — Powered by `djangorestframework-simplejwt` for secure token-based access.
* 📧 **Email Verification System** — Sends verification links with time-limited JWTs for account activation.
* 🧑‍💻 **User Registration & Login APIs** — Supports secure password hashing and authentication.
* ⏱️ **Token Expiry & Validation** — Automatically expires unused verification links for safety.
* 🪪 **Custom User Model** — Extendable for additional fields and roles.
* ⚙️ **SMTP Integration** — Works with Gmail, SendGrid, or any SMTP-compatible email service.

---

### 🧩 Tech Stack

* **Backend:** Django, Django REST Framework
* **Auth:** SimpleJWT (Access & Refresh tokens)
* **Database:** SQLite / PostgreSQL
* **Email:** SMTP (Gmail/SendGrid)

---

### 🧠 How It Works

1. User registers → receives a **verification email** with a JWT link.
2. User clicks the link → **JWT decoded & verified**, account activated.
3. Verified users can log in → receive **JWT access & refresh tokens**.
4. Optional: Add **“magic login”** (passwordless login link) using the same JWT logic.

---

### 🧱 Project Setup

```bash
git clone https://github.com/<your-username>/JWTEmailAuth.git
cd JWTEmailAuth
python -m venv venv
source venv/bin/activate     # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

### ⚙️ Environment Variables

Create a `.env` file or update `settings.py` with your configuration:

```env
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password
SECRET_KEY=your_django_secret_key
DEBUG=True
```

---

### 🧾 API Endpoints

| Method | Endpoint               | Description                                |
| ------ | ---------------------- | ------------------------------------------ |
| POST   | `/api/register/`       | Register new user & send verification link |
| GET    | `/api/verify/<token>/` | Verify user email                          |
| POST   | `/api/login/`          | Login & receive JWT tokens                 |

---

### 🧠 Future Improvements

* 🔁 Resend verification link API
* 🧍 Passwordless “Magic Login” feature
* 📮 Background email sending via Celery
* 🛡️ Refresh token rotation and revocation list

---
## 🖼️ Screenshots

### 📨 Registration & Verification Flow
![Registration Verification Flow](assets/verification.png)

<!-- ### 🔑 Login Token Flow -->
<!-- ![Login Token Flow](assets/login_flow.png) -->

##  Code

### send verification mail


```python

    def send_verification_mail(email,token):
    subject = "This is your verification link :)"
    verification_link = f"http://localhost:8000/api/verify-email/?token={token}"
    message = f"hello!sir :) please verify the link by clicking on the varification link below for Django: {verification_link}"
    send_mail(subject , message , settings.EMAIL_HOST_USER , [email])
```

### Views Register Mail

```python
class RegisterView(APIView):
    def post(self,request):
        email = request.data.get("email")
        password = request.data.get("password")
        bio = request.data.get("bio")

        if User.objects(email=email).first():
            return Response({"error: Email Already Exists"} , status=status.HTTP_400_BAD_REQUEST)

        hashed_pass = make_password(password)
        token = generate_verification_token(email)
        user = User(email=email , password=hashed_pass , bio = bio , verification_token = token)
        user.save()

        send_verification_mail(email,token)

        return Response({"message": "User Registered. Check your Email to verify"})
```
    
### 🧑‍💻 Author

**Srijan Paul**
 Django & Web3 Developer

