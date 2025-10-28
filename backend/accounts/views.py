from django.shortcuts import render
from rest_framework.views import *
from rest_framework_simplejwt import *
from rest_framework.response import *
from rest_framework import *
from .models import User
from .utils import generate_verification_token , send_verification_mail
from django.contrib.auth.hashers import make_password, check_password
from django.http import HttpResponse
from django.conf import settings

from bson import ObjectId



# Create your views here.

def home_response_view(request):
    html_content = "<h1>Welcome Home!</h1><p>This is a raw HTTP response.</p>"
    return HttpResponse(html_content)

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


JWT_SECRET = settings.JWT_SECRET
JWT_ALGORITHM = settings.JWT_ALGORITHM
import jwt


class VerifyEmailView(APIView):
    def get(self,request):
        token = request.GET.get("token")

        try:
            payload = jwt.decode(token, JWT_SECRET , algorithms=[JWT_ALGORITHM])
            user = User.objects(email=payload["email"]).first()

            if user:
                user.is_verified = True
                user.verification_token = ""
                user.save()
                return Response({"message": "Email Verified Successfully" },status=status.HTTP_200_OK)
            
            return Response({"Error":"USER not Found"} , status=status.HTTP_404_NOT_FOUND)
        
        except jwt.ExpiredSignatureError:
            return Response({"Error":"Token Expired"}, status=status.HTTP_400_BAD_REQUEST)
        except jwt.InvalidTokenError:
            return Response({"Error":"Invalid Token"} , status=status.HTTP_400_BAD_REQUEST)
        
from rest_framework_simplejwt.tokens import RefreshToken

class LoginView(APIView):
    def post(self,request):
        email = request.data.get("email")
        password = request.data.get("password")

        user = User.objects(email=email).first()

        if not user:
            return Response({"error":"Invalid Credintials"}, status=status.HTTP_401_UNAUTHORIZED)
        if not user.is_verified:
            return Response({"Error":"email not verified"} , status=status.HTTP_401_UNAUTHORIZED)
        if not check_password(password , user.password):
            return Response({"Error":"Password NOt matcing"} , status=status.HTTP_401_UNAUTHORIZED)
        
        refresh = RefreshToken.for_user(user)
        return Response({
            "Refresh":str(refresh),
            "Access TOken": str(refresh.access_token)
        })


from rest_framework.permissions import *
from rest_framework_simplejwt.authentication import *

class ProfileView(APIView):
    def get(self, request):
        auth_header = request.headers.get("Authorization")

        if not auth_header or not auth_header.startswith("Bearer "):
            return Response({"error": "Missing or invalid Authorization header"}, status=status.HTTP_401_UNAUTHORIZED)

        token = auth_header.split(" ")[1]

        try:
            decoded = jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])
            user_id = decoded.get("user_id")

            user = User.objects(id=ObjectId(user_id)).first()
            if not user:
                return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

            return Response({
                "email": user.email,
                "bio": user.bio,
                "verified": user.is_verified
            }, status=status.HTTP_200_OK)

        except jwt.ExpiredSignatureError:
            return Response({"error": "Token expired"}, status=status.HTTP_401_UNAUTHORIZED)
        except jwt.InvalidTokenError:
            return Response({"error": "Invalid token"}, status=status.HTTP_401_UNAUTHORIZED)
        except Exception as e:
            print("PROFILE ERROR:", e)
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
class LogoutView(APIView):
    def post(self,request):
        return Response({"Message":"Logout successfull"}, status=status.HTTP_409_CONFLICT)
    

