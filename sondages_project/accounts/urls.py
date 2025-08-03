from django.urls import path
from .views import RegisterView
from django.contrib.auth.views import LogoutView


urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),

]
