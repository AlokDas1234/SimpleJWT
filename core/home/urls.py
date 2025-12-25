from django.urls import path
from . import views
from . views import RegisterView,LoginView,ProfileView,LogoutView
from rest_framework_simplejwt.views import TokenRefreshView
urlpatterns = [
    # path('', views.index, name='views_template_urls'),
    path('api/register/', RegisterView.as_view()),
    path('api/login/', LoginView.as_view()),
    path('api/logout/', LogoutView.as_view()),
    path('api/profile/', ProfileView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
"""To refresh token"refresh":"refresh_token in postman body as post request 
and in Header key as Authentication value as Bearer  access_token """