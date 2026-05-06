from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'product', views.ProductViewSet)
router.register(r'student', views.StudentViewSet)

urlpatterns = [
    # API Routes
    path('signup/', views.SignupApi.as_view(), name='signup'),
    path('login/', views.loginApi.as_view(), name='login'),
    
    # Template Routes
    path('', views.login_page, name='login_page'),
    path('login-page/', views.login_page, name='login_page'),
    path('signup-page/', views.signup_page, name='signup_page'),
    path('dashboard-page/', views.products_page, name='dashboard_page'),
    path('products-page/', views.products_page, name='products_page'),
] + router.urls

