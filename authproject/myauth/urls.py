from django.urls import path
from myauth import views
urlpatterns = [
    path('signup/', views.signup,name='signup'),
]
