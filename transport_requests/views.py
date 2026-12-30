from django.contrib import messages
from django.shortcuts import render, redirect

from .forms import QuoteRequestForm
from core.site_data import COMPANY_INFO

def request_quote(request):

    if request.method == 'POST':

        form = QuoteRequestForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Your transportation quotation request '
                'has been submitted successfully.'
            )

            return redirect(
                'transport_requests:request_quote'
            )

    else:

        form = QuoteRequestForm()

    return render(
        request,
        'core/request_quote.html',
        {
            'form': form,
            'company': COMPANY_INFO,
        }
    )