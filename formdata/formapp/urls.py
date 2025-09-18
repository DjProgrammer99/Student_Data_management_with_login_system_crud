from django.contrib import admin
from django.urls import path
from .import views as v

app_name = 'formapp'

urlpatterns = [
    path('',v.Home),
    path("signup/",v.signup_view,name="signup"),
    path("login/",v.login_view,name="login"),
    path("logout/",v.logout_view,name="logout"),
    path('addstudent/',v.Add_student,name='addstudent'),
    path('studentlist/',v.student_list,name='studentlist'),
    path('update<int:id>/',v.student_update,name='edit'),
    path('delete<int:id>/',v.student_delete,name='remove'),
]