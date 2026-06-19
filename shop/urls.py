from django.urls import path
from .views import (
    HomeView,
    ProductListView,
    ProductDetailView,
    RegisterUserView,
    UserLoginView,
    UserLogoutView,
    CartView,
    AddToCartView,
    RemoveFromCartView,
    UpdateCartView,
    CheckoutView,
    OrderDetailView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('products/', ProductListView.as_view(), name='product_list'),
    path('product/<slug:slug>/', ProductDetailView.as_view(), name='product_detail'),
    path('register/', RegisterUserView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
    path('cart/', CartView.as_view(), name='cart'),
    path('cart/add/<int:product_id>/', AddToCartView.as_view(), name='add_to_cart'),
    path('cart/remove/<int:item_id>/', RemoveFromCartView.as_view(), name='remove_from_cart'),
    path('cart/update/<int:item_id>/', UpdateCartView.as_view(), name='update_cart'),
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('order/<int:pk>/', OrderDetailView.as_view(), name='order_detail'),
]