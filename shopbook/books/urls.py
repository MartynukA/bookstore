from django.urls import path
from .views import index, book_detail, category_detail, cart_detail, cart_add, cart_remove, checkout, order_success

urlpatterns = [
    path('', index, name='index'),
    path('books/<int:pk>/', book_detail, name='book_detail'),
    path('categories/<int:pk>/', category_detail, name='category_detail'),
    path('cart/', cart_detail, name='cart_detail'),
    path('cart/add/<int:pk>/', cart_add, name='cart_add'),
    path('cart/remove/<int:pk>/', cart_remove, name='cart_remove'),
    path('checkout/', checkout, name='checkout'),
    path('order/success/<int:order_id>/', order_success, name='order_success'),
]