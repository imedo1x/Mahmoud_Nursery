from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Tank, BabyFish

# Tanks
class TankListView(ListView):
    model = Tank
    template_name = 'fish_nursery/tank_list.html'
    context_object_name = 'tanks'

class TankCreateView(CreateView):
    model = Tank
    fields = ['name', 'capacity', 'water_type', 'location', 'notes']
    template_name = 'fish_nursery/form.html'
    success_url = reverse_lazy('tank_list')

class TankUpdateView(UpdateView):
    model = Tank
    fields = ['name', 'capacity', 'water_type', 'location', 'notes']
    template_name = 'fish_nursery/form.html'
    success_url = reverse_lazy('tank_list')

class TankDeleteView(DeleteView):
    model = Tank
    template_name = 'fish_nursery/confirm_delete.html'
    success_url = reverse_lazy('tank_list')

# BabyFish
class BabyFishListView(ListView):
    model = BabyFish
    template_name = 'fish_nursery/fish_list.html'
    context_object_name = 'fishes'

class BabyFishCreateView(CreateView):
    model = BabyFish
    fields = ['species', 'birth_date', 'health_status', 'tank']
    template_name = 'fish_nursery/form.html'
    success_url = reverse_lazy('fish_list')

class BabyFishUpdateView(UpdateView):
    model = BabyFish
    fields = ['species', 'birth_date', 'health_status', 'tank']
    template_name = 'fish_nursery/form.html'
    success_url = reverse_lazy('fish_list')

class BabyFishDeleteView(DeleteView):
    model = BabyFish
    template_name = 'fish_nursery/confirm_delete.html'
    success_url = reverse_lazy('fish_list')
