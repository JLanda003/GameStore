from django.urls import path
from .views import Login, Client, User
from modules.employees.views import Employee

urlpatterns = [
  path("login/", Login.as_view()),
  path("client/", Client.as_view()),
  path("client/<int:id>/", Client.as_view()),
  path("user/", User.as_view()),
  path("user/<int:id>/", User.as_view()),
  path("employee/", Employee.as_view()),
  path("employee/<int:id>/", Employee.as_view()),
]