from django.shortcuts import render
from django.contrib import messages
from django.shortcuts import redirect

from .forms import ContactEnquiryForm

from .site_data import (
    COMPANY_INFO,
    TRANSPORT_SERVICES,
    SERVICE_AREAS,
)

def home(request):

    context = {
        "company": COMPANY_INFO,
        "services": TRANSPORT_SERVICES[:3],
    }

    return render(request, "core/home.html", context)

def about(request):

    context = {
        "company": COMPANY_INFO,
    }

    return render(request, "core/about.html", context)

def services(request):

    context = {
        "company": COMPANY_INFO,
        "services": TRANSPORT_SERVICES,
    }

    return render(request, "core/services.html", context)

def service_areas(request):

    context = {
        "company": COMPANY_INFO,
        "areas": SERVICE_AREAS,
    }

    return render(request, "core/service_areas.html", context)

def contact(request):

    if request.method == 'POST':

        form = ContactEnquiryForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Your enquiry has been submitted successfully.'
            )

            return redirect('core:contact')

        messages.error(
            request,
            'Please correct the errors below.'
        )

    else:

        form = ContactEnquiryForm()

    context = {
        'company': COMPANY_INFO,
        'form': form,
    }

    return render(
        request,
        'core/contact.html',
        context
    )