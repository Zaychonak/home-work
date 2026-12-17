from django.urls import path
from .views import (home, login_user, logout_user, register, create_category, 
                    show_all_categories, show_categories, show_products,
                      show_all_products, likes, see_pro, product, get_product, profile,
                      user_products, update_product, delete_product, activate)

from .views import ( ProductCreateView)

urlpatterns = [
    path('', home, name = 'home'),
    path('register/', register, name = 'register'),
    path('login_user/', login_user, name = 'login_user'),
    path('logout_user/', logout_user, name = 'logout_user'),
    path('create_category/', create_category, name='create_category'),
    # path('create_product/', create_product, name='create_product'),

    path('show_all_categories/', show_all_categories, name='show_all_categories'),
    path('show_categories/<int:pk>/', show_categories, name='show_categories'),
    path('products/', show_all_products, name='show_all_products'),
    path('show_products/<int:pk>/', show_products, name='show_products'),
    path('see_pro/<int:pk>/', see_pro, name='see_pro'),
    path('product/<int:pk>/', product, name='product'),
    path('get_product/', get_product, name='get_product'),
    path('like_product/<int:pk>/', likes, name='likes.product'),
    path('profile/',profile, name='profile' ),
    path('user_products/',user_products, name='user_products' ),
    path('update_product/<int:pk>',update_product, name='update_product' ),
    path('delete_product/<int:pk>',delete_product, name='delete_product' ),
    path('activate/<str:uidb64>/<str:token>/', activate, name='activate'),


    path('create_pro/', ProductCreateView.as_view(), name='create_products' ),


]
