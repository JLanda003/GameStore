from django.urls import path
from .views import ProductsView, StocksView

urlpatterns = [
  path("product/", ProductsView.as_view()),
  path("product/<int:id>/", ProductsView.as_view()),
  path("stock/", StocksView.as_view()),
  path("stock/<int:id>/", StocksView.as_view()),
]