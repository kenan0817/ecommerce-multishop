from django.urls import path
from .import views
app_name='shop'
urlpatterns = [
    path('',views.home,name='home'),
    path('product-detail/',views.product_detail,name='product-detail'),
    path('product-list/',views.product_list,name='product-list'),
]
