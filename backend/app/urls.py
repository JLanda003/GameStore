from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/admin/', include('modules.administrators.urls')),
    path('api/v1/gestor/', include('modules.orders.urls')),
    path('api/v1/warehouse/', include('modules.products.urls')),
]
