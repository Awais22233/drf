from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product, Student
from .serializers import StudentSerializer , loginSerializer , ProductSerializer ,SignupSerializer
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets


# Create your views here.

# ============ TEMPLATE VIEWS ============
def login_page(request):
    return render(request, 'login.html')

def signup_page(request):
    return render(request, 'signup.html')

def products_page(request):
    return render(request, 'products.html')


class SignupApi(APIView):
    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token, _ = Token.objects.get_or_create(user=user)
            return Response({
                'status': 'True',
                'message': 'User created successfully',
                'data': {'token': token.key}
            }, status=201)
        return Response({'status': 'False', 'errors': serializer.errors}, status=400)


# class StudentApiView(APIView):
#     permission_classes = [IsAuthenticated]
#     def get(self, request):
#         student = Student.objects.all()
#         serializer = StudentSerializer(student, many=True)
#         return Response(serializer.data)
    
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]

# class ProductApiView(APIView):
#     permission_classes = [IsAuthenticated]
#     def get(self, request):
#         product = Product.objects.all()
#         serializer = ProductSerializer(product, many=True)
#         return Response(serializer.data)

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]


# class ProductDetailApiView(APIView):
#     permission_classes = [IsAuthenticated]
#     def get(self, request,pk):
#         Product_obj = Product.objects.get(pk=pk)
#         serializer = ProductSerializer(Product_obj)
#         return Response(serializer.data)


class loginApi(APIView):
    def post(self, request):
        data = request.data
        serializer = loginSerializer(data=data)

        if not serializer.is_valid():
            return Response(
                {
                    'status': 'error',
                    'data': serializer.errors
                },
                status=400
            )

        username = serializer.validated_data.get('username')
        password = serializer.validated_data.get('password')

        user_obj = authenticate(username=username, password=password)
        if user_obj:
            token, _ = Token.objects.get_or_create(user=user_obj)
            print(token.key)
            return Response(
                {

                    'status': 'True',
                     'data' : {'token' : token.key}
                },
                status=200
            )  


        return Response(
            {
                'status': 'False',
                'data': {},
                'message': 'Invalid credentials'
            },
            status=200
        )
