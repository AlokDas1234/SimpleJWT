from .serializers import RegisterSerializer
from rest_framework.decorators import  api_view
from rest_framework.views import  APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated,AllowAny

class RegisterView(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        data=request.data
        serializer=RegisterSerializer(data=data)
        if serializer.is_valid():
            user=serializer.save()
            return Response({
                "message":"User created successfully",
                 "status":True,
                "data":serializer.data
            },status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        data=request.data
        username=data.get("username")
        password=data.get("password")
        user=User.objects.filter(username=username).first()
        if user and user.check_password(password):
            refresh=RefreshToken.for_user(user)#“Create a new refresh token for this specific user.”
            return Response({
                "access_token":str(refresh.access_token),
                    "refresh_token":str(refresh)
            })
        return Response({"message":"Invalid credentials"},status=status.HTTP_400_BAD_REQUEST)



class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        refresh = request.data.get('refresh')
        token = RefreshToken(refresh)
        token.blacklist()
        return Response({'message': 'Logged out'})

class ProfileView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        user=request.user
        serializer=RegisterSerializer(user)
        return Response(serializer.data)




