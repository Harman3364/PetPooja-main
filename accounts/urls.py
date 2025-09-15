from django.urls import path
from .views import(
        LoginView, 
        RegisterView,
        VerifyOTPView,
        ResetPasswordView,
        ProfileView,
        ForgotPasswordRequestView,
        UserProfileUpdateView,
        RoleDetailView,
        UpdateProfileImageView,
        RoleListCreateView,
        CustomerListCreateView, 
        CustomerDetailView,
        CustomerHistory
)

    
urlpatterns = [
        # Authentication
        path('login/',LoginView.as_view()),
        path('register-user/',RegisterView.as_view()),
        path('verify-otp/',VerifyOTPView.as_view()),
        path('new-password/',ResetPasswordView.as_view()),
        path('forget-password/',ForgotPasswordRequestView.as_view()),
        # Profile
        path('profile/',ProfileView.as_view()),
        path('update-profile/',UserProfileUpdateView.as_view()),
        path('update-profile-image/',UpdateProfileImageView.as_view()),
        # Roles
        path('roles/',RoleListCreateView.as_view()),
        path('roles/<int:pk>/',RoleDetailView.as_view()),
        # Customer

        path("customers/", CustomerListCreateView.as_view(), name="customer-list"),
        path("customers/<int:pk>/", CustomerDetailView.as_view(), name="customer-detail"),
        
        path("customer-history/",CustomerHistory.as_view())

]
