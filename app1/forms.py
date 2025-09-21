from django import forms

class HeartAttackForm(forms.Form):
    age = forms.IntegerField(
        label='Age', min_value=29, max_value=76,
        widget=forms.NumberInput(attrs={'placeholder': '29 - 76'})
    )
    sex = forms.ChoiceField(
        label='Sex', choices=[(0, 'Female'), (1, 'Male')],
        widget=forms.Select(attrs={'title': '0: Female, 1: Male'})
    )
    chest_pain_type = forms.ChoiceField(
        label='Chest Pain Type',
        choices=[
            (0, 'Typical Angina'),
            (1, 'Atypical Angina'),
            (2, 'Non-anginal Pain'),
            (3, 'Asymptomatic')
        ],
        widget=forms.Select(attrs={'title': 'Chest pain type categories'})
    )
    resting_bp = forms.IntegerField(
        label='Resting Blood Pressure', min_value=94, max_value=197,
        widget=forms.NumberInput(attrs={'placeholder': '94 - 197'})
    )
    cholesterol = forms.IntegerField(
        label='Cholesterol', min_value=126, max_value=557,
        widget=forms.NumberInput(attrs={'placeholder': '126 - 557'})
    )
    fasting_bs = forms.ChoiceField(
        label='Fasting Blood Sugar > 120 mg/dl', choices=[(0, 'No'), (1, 'Yes')],
        widget=forms.Select(attrs={'title': '0: No, 1: Yes'})
    )
    resting_ecg = forms.ChoiceField(
        label='Resting ECG',
        choices=[
            (0, 'Normal'),
            (1, 'ST-T wave abnormality'),
            (2, 'Left ventricular hypertrophy')
        ],
        widget=forms.Select(attrs={'title': 'Resting ECG categories'})
    )
    max_heart_rate = forms.IntegerField(
        label='Max Heart Rate', min_value=71, max_value=200,
        widget=forms.NumberInput(attrs={'placeholder': '71 - 200'})
    )
    exercise_angina = forms.ChoiceField(
        label='Exercise Induced Angina', choices=[(0, 'No'), (1, 'Yes')],
        widget=forms.Select(attrs={'title': '0: No, 1: Yes'})
    )
    oldpeak = forms.FloatField(
        label='Oldpeak', min_value=0.0, max_value=6.2,
        widget=forms.NumberInput(attrs={'placeholder': '0.0 - 6.2', 'step': '0.1'})
    )
    slope = forms.ChoiceField(
        label='Slope',
        choices=[
            (0, 'Upsloping'),
            (1, 'Flat'),
            (2, 'Downsloping')
        ],
        widget=forms.Select(attrs={'title': 'Slope categories'})
    )
    major_vessels = forms.IntegerField(
        label='Major Vessels', min_value=0, max_value=4,
        widget=forms.NumberInput(attrs={'placeholder': '0 - 4'})
    )
    thalassemia = forms.ChoiceField(
        label='Thalassemia',
        choices=[
            (0, 'Normal'),
            (1, 'Fixed defect'),
            (2, 'Reversible defect'),
            (3, 'Not described')
        ],
        widget=forms.Select(attrs={'title': 'Thalassemia categories'})
    )
