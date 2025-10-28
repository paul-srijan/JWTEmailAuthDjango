from django.shortcuts import render
import jwt 
from django.conf import settings
from datetime import datetime,timedelta

from django.core.mail import send_mail

JWT_SECRET = settings.JWT_SECRET
JWT_ALGORITHM = settings.JWT_ALGORITHM

# Create your views here.

def generate_verification_token(email):
    payload = {
        "email" : email,
        "exp" : datetime.now() + timedelta(hours=1)
    }

    return jwt.encode(payload, JWT_SECRET , algorithm=JWT_ALGORITHM)


# send verification mail

def send_verification_mail(email,token):
    subject = "This is your verification link :)"
    verification_link = f"http://localhost:8000/api/verify-email/?token={token}"
    message = f"hello!sir :) please verify the link by clicking on the varification link below for Django: {verification_link}"
    send_mail(subject , message , settings.EMAIL_HOST_USER , [email])

    