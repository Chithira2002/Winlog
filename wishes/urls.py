from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_wish, name='add_wish'),
    path('', views.wish_list, name='wish_list'),
    path('update-status/<int:wish_id>/', views.update_wish_status, name='update_wish_status'),
    path('edit/<int:wish_id>/', views.edit_wish, name='edit_wish'),
]