from django.urls import path
from .views import *

urlpatterns = [
    path('',home,name='home'),
    path('detail/<int:id>/',detail_elon,name='detail'),
    path('filter/<int:category_id>/',filter_category,name='filter'),
    path('add/category/',add_category,name='add_category'),
    path('add/elon/',add_elon,name='add_elon'),
    path('delete/<int:id>/',delete_elon,name='delete'),
    path('update/<int:id>/',update_elon,name='update'),
    path('categories/',category_list,name='category_list'),
    path('category/update/<int:id>/',category_update,name='category_update'),
    path('category/delete/<int:id>/',category_delete,name='category_delete'),
    path('add/comment/',add_comment,name='add_comment'),
    path('update/comment/<int:id>/',update_comment,name='update_comment'),
    path('delete/comment/<int:id>/',delete_comment,name='delete_comment'),
    path('save/elon/<int:id>/',save_elon,name='save_elon'),
]