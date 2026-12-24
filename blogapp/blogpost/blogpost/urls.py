from django.urls import path
from . import views
urlpatterns = [
   path('', view=views.viewpost, name='viewpost'),
   path('employee/',view=views.employee, name='employee')
]