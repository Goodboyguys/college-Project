from django import views
from django.contrib import admin
from django.urls import path
from myapp.views import *
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', base, name='base'),
    path('login/', login_view, name='login_view'),
    path('cart/', cart, name='cart'),
    path('register/', register_view, name='register_view'),
    path('api/products/', product_list, name='product_list'),
    path('api/products/<int:pk>/', product_detail, name='product_detail'),
    path('add-to-cart/<int:pk>/', add_to_cart, name='add_to_cart'),
    path("remove-from-cart/<int:pk>/",remove_from_cart, name="remove_from_cart"),
    path("delete-from-cart/<int:pk>/", delete_from_cart, name="delete_from_cart"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)