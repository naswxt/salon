from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import AppointmentForm
from datetime import time
from django.http import JsonResponse
from datetime import time

def register(request):
    form = UserCreationForm()
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/accounts/login/')
        else:
            form = UserCreationForm()

    return render(request, 'register.html', {'form': form})
    
@login_required
def profile(request) :
    appointments = Appointment.objects.filter(user=request.user)

    return render(request, 'profile.html', {
        'appointments': appointments
    })

def home(request):
    return render(request, 'home.html')

@login_required
def book(request):
    slots = get_slots()

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user = request.user

            if Appointment.objects.filter(
                master=appointment.master,
                date=appointment.date,
                time=appointment.time
            ).exists():
                return render(request, 'book.html', {
                    'form': form,
                    'error': 'Цей час зайнятий'
                })
            
            appointment.save()
            return redirect('profile')
    else:
        form = AppointmentForm()

    return render(request, 'book.html', {
        'form': form,
        'slots': slots
    })

        
    
def get_slots():
    return [
        time(9,0), time(10,0), time(11,0),
        time(12,0), time(13,0), time(14,0),
        time(15,0), time(16,0), time(17,0),
    ]

def events(request):
    appointments = Appointment.objects.all()\
    
    data = []

    for a in appointments:
        data.appens({
            "title": f"{a.master} ({a.service})",
            "start": f"{a.date}T{a.time}"
        })

    return JsonResponse(data, safe=False)

def calendar_view(request):
    return render(request, 'calendar.html')

def book(request):
    date = request.GET.get('date')

    form = AppointmentForm(initial={'date': date})

    return render(request, 'book.html', {'form': form})

def get_slots():
    return [
        time(9,0), time(10,0), time(11,0),
        time(12,0), time(13,0), time(14,0),
        time(15,0), time(16,0), time(17,0),
    ]

