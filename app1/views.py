from django.shortcuts import render, redirect
import pickle
import pandas as pd
import logging
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import HeartAttackForm
from .models import Prediction
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

logger = logging.getLogger(__name__)

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('predict')
    else:
        form = UserCreationForm()
    return render(request, 'app1/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('predict')
    else:
        form = AuthenticationForm()
    return render(request, 'app1/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def predict_heart_attack(request):
    # Check if user is authenticated
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = HeartAttackForm(request.POST)
        if form.is_valid():
            # Load the model
            try:
                with open('app1/heart_attack_model.pkl', 'rb') as f:
                    model = pickle.load(f)
            except AttributeError as e:
                logger.error(f"Model loading error: {e}")
                if '_RemainderColsList' in str(e):
                    return render(request, 'app1/result.html', {
                        'result': 'Model compatibility error. Please contact administrator to retrain the model.',
                        'error': 'Scikit-learn version compatibility issue'
                    })
                else:
                    return render(request, 'app1/result.html', {
                        'result': 'Model loading error. Please contact administrator.',
                        'error': str(e)
                    })
            except Exception as e:
                logger.error(f"Unexpected error loading model: {e}")
                return render(request, 'app1/result.html', {
                    'result': 'Unexpected error occurred. Please contact administrator.',
                    'error': str(e)
                })
            
            # Get form data
            data = {
                'Age': form.cleaned_data['age'],
                'Sex': int(form.cleaned_data['sex']),
                'ChestPainType': int(form.cleaned_data['chest_pain_type']),
                'RestingBP': form.cleaned_data['resting_bp'],
                'Cholesterol': form.cleaned_data['cholesterol'],
                'FastingBS': int(form.cleaned_data['fasting_bs']),
                'RestingECG': int(form.cleaned_data['resting_ecg']),
                'MaxHeartRate': form.cleaned_data['max_heart_rate'],
                'ExerciseAngina': int(form.cleaned_data['exercise_angina']),
                'Oldpeak': form.cleaned_data['oldpeak'],
                'Slope': int(form.cleaned_data['slope']),
                'MajorVessels': form.cleaned_data['major_vessels'],
                'Thalassemia': int(form.cleaned_data['thalassemia'])
            }
            
            # Create DataFrame
            df = pd.DataFrame([data])
            
            # Predict
            prediction = model.predict(df)[0]
            
            result = "High risk of heart attack" if prediction == 1 else "Low risk of heart attack"
            
            # Save prediction to DB
            Prediction.objects.create(
                user=request.user,
                age=data['Age'],
                sex=data['Sex'],
                chest_pain_type=data['ChestPainType'],
                resting_bp=data['RestingBP'],
                cholesterol=data['Cholesterol'],
                fasting_bs=data['FastingBS'],
                resting_ecg=data['RestingECG'],
                max_heart_rate=data['MaxHeartRate'],
                exercise_angina=data['ExerciseAngina'],
                oldpeak=data['Oldpeak'],
                slope=data['Slope'],
                major_vessels=data['MajorVessels'],
                thalassemia=data['Thalassemia'],
                prediction_result=result
            )
            
            return render(request, 'app1/result.html', {'result': result})
    else:
        form = HeartAttackForm()
    
    return render(request, 'app1/form.html', {'form': form})
