from django.db import models

class Tank(models.Model):
    WATER_CHOICES = [
        ('fresh', 'ماء عذب'),
        ('salt', 'ماء مالح'),
    ]
    name = models.CharField('اسم الحوض', max_length=100, unique=True)
    capacity = models.PositiveIntegerField('السعة (عدد الأسماك)')
    water_type = models.CharField('نوع الماء', max_length=10, choices=WATER_CHOICES)
    location = models.CharField('الموقع', max_length=100, blank=True)
    notes = models.TextField('ملاحظات', blank=True)

    def __str__(self):
        return self.name


class BabyFish(models.Model):
    HEALTH_CHOICES = [
        ('good', 'جيدة'),
        ('sick', 'مريضة'),
        ('care', 'بحاجة لعناية'),
    ]
    species = models.CharField('النوع', max_length=100)
    birth_date = models.DateField('تاريخ الميلاد', null=True, blank=True)
    health_status = models.CharField('الحالة الصحية', max_length=10, choices=HEALTH_CHOICES, default='good')
    tank = models.ForeignKey(Tank, on_delete=models.CASCADE, related_name='fishes', verbose_name='الحوض')

    def __str__(self):
        return f"{self.species} - {self.tank.name}"


class Caretaker(models.Model):
    name = models.CharField('الاسم', max_length=100)
    phone = models.CharField('الهاتف', max_length=20, blank=True)
    experience_years = models.PositiveIntegerField('سنوات الخبرة', default=0)

    def __str__(self):
        return self.name


class CareSchedule(models.Model):
    TASK_CHOICES = [
        ('feed', 'إطعام'),
        ('clean', 'تنظيف'),
        ('check', 'متابعة صحية'),
    ]
    date = models.DateField('التاريخ')
    task = models.CharField('المهمة', max_length=10, choices=TASK_CHOICES)
    caretaker = models.ForeignKey(Caretaker, on_delete=models.SET_NULL, null=True, verbose_name='المُعتني')
    tank = models.ForeignKey(Tank, on_delete=models.CASCADE, verbose_name='الحوض')
    notes = models.TextField('ملاحظات', blank=True)

    def __str__(self):
        return f"{self.get_task_display()} - {self.date}"
