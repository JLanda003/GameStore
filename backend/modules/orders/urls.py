from django.urls import path
from .views import Order, OrderDetail, Payment, Send

urlpatterns = [
    path("order/", Order.as_view()),
    path("order/<int:id>/", Order.as_view()),
    path("order-detail/", OrderDetail.as_view()),
    path("order-detail/<int:id>/", OrderDetail.as_view()),
    path("payment/", Payment.as_view()),
    path("payment/<int:id>/", Payment.as_view()),
    path("send/", Send.as_view()),
    path("send/<int:id>/", Send.as_view()),
]
