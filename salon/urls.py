from django.contrib import admin
from django.urls import path, include
from booking import views

urlpatterns = [
    path('', include('booking.urls')),
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('calendar/', views.calendar_view, name='calendar'),
    path('events/', views.events, name='events'),
]
