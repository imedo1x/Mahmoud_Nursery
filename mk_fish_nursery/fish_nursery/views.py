from django.urls import reverse_lazy
from django.utils import timezone
from datetime import timedelta
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Tank, BabyFish, Caretaker, CareSchedule

# Tanks (existing)
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Tank, BabyFish, Caretaker, CareSchedule

class TankListView(ListView):
    model = Tank
    template_name = 'fish_nursery/homepage.html'  # Updated template name
    context_object_name = 'tanks'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # All fish
        fishes = BabyFish.objects.all()
        context['fishes'] = fishes
        context['total_fishes'] = fishes.count()
        
        # All caretakers
        caretakers = Caretaker.objects.all()
        context['caretakers'] = caretakers
        context['total_caretakers'] = caretakers.count()
        
        # Total tanks
        context['total_tanks'] = context['tanks'].count()
        
        # Upcoming schedules (next 7 days)
        today = timezone.now().date()
        next_week = today + timedelta(days=7)
        upcoming_schedules = CareSchedule.objects.filter(date__range=[today, next_week]).order_by('date')
        context['upcoming_schedules'] = upcoming_schedules
        context['active_schedules'] = upcoming_schedules
        
        # Fish that need care
        care_needed_fish = BabyFish.objects.filter(health_status__in=['sick', 'care'])
        context['care_needed_fish'] = care_needed_fish
        
        return context


class TankCreateView(CreateView):
    model = Tank
    fields = ['name', 'capacity', 'water_type', 'location', 'notes']
    template_name = 'fish_nursery/tank_form.html'
    success_url = reverse_lazy('tank_list')

class TankUpdateView(UpdateView):
    model = Tank
    fields = ['name', 'capacity', 'water_type', 'location', 'notes']
    template_name = 'fish_nursery/tank_form.html'
    success_url = reverse_lazy('tank_list')

class TankDeleteView(DeleteView):
    model = Tank
    template_name = 'fish_nursery/tank_confirm_delete.html'
    success_url = reverse_lazy('tank_list')


# BabyFish (existing)
class BabyFishListView(ListView):
    model = BabyFish
    template_name = 'fish_nursery/fish_list.html'
    context_object_name = 'fishes'

class BabyFishCreateView(CreateView):
    model = BabyFish
    fields = ['species', 'birth_date', 'health_status', 'tank']
    template_name = 'fish_nursery/fish_form.html'
    success_url = reverse_lazy('fish_list')

class BabyFishUpdateView(UpdateView):
    model = BabyFish
    fields = ['species', 'birth_date', 'health_status', 'tank']
    template_name = 'fish_nursery/fish_form.html'
    success_url = reverse_lazy('fish_list')

class BabyFishDeleteView(DeleteView):
    model = BabyFish
    template_name = 'fish_nursery/fish_confirm_delete.html'
    success_url = reverse_lazy('fish_list')


# Caretaker (NEW)
class CaretakerListView(ListView):
    model = Caretaker
    template_name = 'fish_nursery/caretaker_list.html'
    context_object_name = 'caretakers'

class CaretakerCreateView(CreateView):
    model = Caretaker
    fields = ['name', 'phone', 'experience_years']
    template_name = 'fish_nursery/caretaker_form.html'
    success_url = reverse_lazy('caretaker_list')

class CaretakerUpdateView(UpdateView):
    model = Caretaker
    fields = ['name', 'phone', 'experience_years']
    template_name = 'fish_nursery/caretaker_form.html'
    success_url = reverse_lazy('caretaker_list')

class CaretakerDeleteView(DeleteView):
    model = Caretaker
    template_name = 'fish_nursery/caretaker_confirm_delete.html'
    success_url = reverse_lazy('caretaker_list')


# CareSchedule (NEW)
class CareScheduleListView(ListView):
    model = CareSchedule
    template_name = 'fish_nursery/schedule_list.html'
    context_object_name = 'schedules'

class CareScheduleCreateView(CreateView):
    model = CareSchedule
    # if your model has extra fields (e.g. notes) you can add them here
    fields = ['date', 'task', 'caretaker', 'tank']
    template_name = 'fish_nursery/schedule_form.html'
    success_url = reverse_lazy('schedule_list')

class CareScheduleUpdateView(UpdateView):
    model = CareSchedule
    fields = ['date', 'task', 'caretaker', 'tank']
    template_name = 'fish_nursery/schedule_form.html'
    success_url = reverse_lazy('schedule_list')

class CareScheduleDeleteView(DeleteView):
    model = CareSchedule
    template_name = 'fish_nursery/schedule_confirm_delete.html'
    success_url = reverse_lazy('schedule_list')
