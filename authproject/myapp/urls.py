from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home,name='home'),
    path('contacts/', views.contacts,name='contacts'),
    path('dashboard/', views.dashboard,name='dashboard'),
    path('data_security/ ', views.data_security,name='data_security'),
    path('liscense_policy/', views.liscense_policy,name='liscense_policy'),
    path('user_agreement/', views.user_agreement,name='user_agreement'),
    
]
