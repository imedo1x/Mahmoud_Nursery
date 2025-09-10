from django.urls import path
from . import views

urlpatterns = [
    # Tanks
    path('', views.TankListView.as_view(), name='tank_list'),
    path('tanks/add/', views.TankCreateView.as_view(), name='tank_add'),
    path('tanks/<int:pk>/edit/', views.TankUpdateView.as_view(), name='tank_edit'),
    path('tanks/<int:pk>/delete/', views.TankDeleteView.as_view(), name='tank_delete'),

    # BabyFish
    path('fishes/', views.BabyFishListView.as_view(), name='fish_list'),
    path('fishes/add/', views.BabyFishCreateView.as_view(), name='fish_add'),
    path('fishes/<int:pk>/edit/', views.BabyFishUpdateView.as_view(), name='fish_edit'),
    path('fishes/<int:pk>/delete/', views.BabyFishDeleteView.as_view(), name='fish_delete'),
]
