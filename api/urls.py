from django.urls import path
from .views import current_user, my_logs, create_log_api
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [

    # JWT AUTH
    path("login/", TokenObtainPairView.as_view(), name="token_obtain"),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # USER
    path("me/", current_user),

    # LOGS
    path("logs/", my_logs),
    path("logs/create/", create_log_api),
]