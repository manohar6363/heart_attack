from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Prediction

class PredictionInline(admin.TabularInline):
    model = Prediction
    extra = 0
    readonly_fields = ('age', 'sex', 'chest_pain_type', 'resting_bp', 'cholesterol', 'fasting_bs', 'resting_ecg', 'max_heart_rate', 'exercise_angina', 'oldpeak', 'slope', 'major_vessels', 'thalassemia', 'prediction_result', 'created_at')
    can_delete = False
    show_change_link = True

class UserAdmin(BaseUserAdmin):
    inlines = (PredictionInline,)

class PredictionAdmin(admin.ModelAdmin):
    list_display = ('user', 'age', 'sex', 'chest_pain_type', 'resting_bp', 'cholesterol', 'fasting_bs', 'resting_ecg', 'max_heart_rate', 'exercise_angina', 'oldpeak', 'slope', 'major_vessels', 'thalassemia', 'prediction_result', 'created_at')
    list_filter = ('prediction_result', 'created_at')
    search_fields = ('user__username',)

admin.site.unregister(User)
admin.site.register(User, UserAdmin)
admin.site.register(Prediction, PredictionAdmin)
