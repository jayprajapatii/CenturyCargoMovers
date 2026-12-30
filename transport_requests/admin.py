from django.contrib import admin

from .models import QuoteRequest

@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer_name',
        'email',
        'phone',
        'pickup_date',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'pickup_date',
        'created_at',
    )

    search_fields = (
        'customer_name',
        'email',
        'phone',
        'pickup_address',
        'delivery_address',
    )

    readonly_fields = ('created_at',)