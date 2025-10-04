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

    # Caretakers
    path('caretakers/', views.CaretakerListView.as_view(), name='caretaker_list'),
    path('caretakers/add/', views.CaretakerCreateView.as_view(), name='caretaker_add'),
    path('caretakers/<int:pk>/edit/', views.CaretakerUpdateView.as_view(), name='caretaker_edit'),
    path('caretakers/<int:pk>/delete/', views.CaretakerDeleteView.as_view(), name='caretaker_delete'),

    # Schedules
    path('schedules/', views.CareScheduleListView.as_view(), name='schedule_list'),
    path('schedules/add/', views.CareScheduleCreateView.as_view(), name='schedule_add'),
    path('schedules/<int:pk>/edit/', views.CareScheduleUpdateView.as_view(), name='schedule_edit'),
    path('schedules/<int:pk>/delete/', views.CareScheduleDeleteView.as_view(), name='schedule_delete'),
]
