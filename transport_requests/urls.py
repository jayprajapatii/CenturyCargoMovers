from django.urls import path

from . import views

app_name = 'transport_requests'

urlpatterns = [

    path(
        'request-quote/',
        views.request_quote,
        name='request_quote'
    ),

]