from django.urls import path,include
from .views import EmployeeProfileViewsets
from rest_framework.routers import DefaultRouter

# For JWT token Obtain
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

router = DefaultRouter()
router.register('employees',EmployeeProfileViewsets)

urlpatterns = [

    path('',include(router.urls)),
    path('token/',TokenObtainPairView.as_view(),name='token_obtain'),
    path('token/refresh/',TokenRefreshView.as_view(),name='token_refresh'),
]