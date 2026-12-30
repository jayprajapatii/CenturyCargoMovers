from django.contrib import admin
from .models import ContactEnquiry

@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'email',
        'phone',
        'subject',
        'created_at',
        'is_resolved',
    )

    list_filter = (
        'is_resolved',
        'created_at',
    )

    search_fields = (
        'name',
        'email',
        'phone',
        'subject',
    )

    readonly_fields = ('created_at',)