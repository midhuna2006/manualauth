from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/',views.login_view, name='login_view'),
    path('',views.dashboard, name='dashboard'),
    path('logout/',views.logout_view, name='logout_view'),
    path('sendmail/',views.greet,name='send_mail'),
    path('',views.dashboard,name='dashboard'),
]