from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('add/',views.add_achievement,name='add_achievement'),
    path('list/',views.achievement_list,name='achievement_list'),
    path('timeline/', views.timeline, name='timeline'),
    path('edit/<int:id>/',views.edit_achievement,name='edit_achievement'),
    path('delete/<int:id>/',views.delete_achievement,name='delete_achievement'),

    path('profile/',views.profile,name='profile'),

]