from django.urls import path
from . import views

from rest_framework_simplejwt.views import (
    TokenObtainPairView,TokenRefreshView,
    #TokenRefreshView,
)

urlpatterns = [
    path('',views.endpoints),
    path('advocates/', views.advocate_list),
    path('advocates/<str:username>/', views.advocate_detail),

    path('companies/', views.companies_list),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
