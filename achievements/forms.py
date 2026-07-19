from django import forms
from .models import Achievement

class AchievementForm(forms.ModelForm):
    class Meta:
        model = Achievement
        fields = [
            'title',
            'description',
            'category',
            'achievement_date'
        ]

        widgets = {
            'achievement_date': forms.DateInput(
                attrs={'type': 'date'}
            )
        }