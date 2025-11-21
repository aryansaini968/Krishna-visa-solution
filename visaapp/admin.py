from django.contrib import admin
from .models import Banner, Service, Destination, Enquiry, Testimonial, VisaApplication
from .models import ContactInquiry, VisaEnquiry


# ------------------------------
# 1️⃣ Banner Admin
# ------------------------------
@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'button_text')
    search_fields = ('title', 'subtitle')
    list_per_page = 10


# ------------------------------
# 2️⃣ Service Admin
# ------------------------------
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon')
    search_fields = ('title', 'description')
    list_per_page = 10


# ------------------------------
# 3️⃣ Destination Admin
# ------------------------------
@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('country_name',)
    search_fields = ('country_name',)
    list_per_page = 10


# ------------------------------
# 4️⃣ Enquiry Admin
# ------------------------------
@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'service', 'destination_country', 'created_at')
    list_filter = ('service', 'destination_country', 'created_at')
    search_fields = ('full_name', 'email', 'phone', 'message')
    readonly_fields = ('created_at',)
    list_per_page = 20

    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'email', 'phone')
        }),
        ('Service Details', {
            'fields': ('service', 'destination_country', 'message', 'supporting_document')
        }),
        ('Timestamp', {
            'fields': ('created_at',)
        }),
    )


# ------------------------------
# 5️⃣ Testimonial Admin
# ------------------------------
@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'country')
    list_filter = ('rating', 'country')
    search_fields = ('name', 'message', 'country')
    list_per_page = 10



@admin.register(VisaApplication)
class VisaApplicationAdmin(admin.ModelAdmin):
    # Columns to display in admin list view
    list_display = (
        'first_name', 'last_name', 'email', 'phone_number', 
        'visa_type', 'submitted_at'
    )
    
    # Fields to filter by in sidebar
    list_filter = ('visa_type', 'gender', 'nationality', 'submitted_at')
    
    # Searchable fields
    search_fields = ('first_name', 'last_name', 'email', 'passport_number', 'phone_number')
    
    # Ordering
    ordering = ('-submitted_at',)
    
    # Optional: Make some fields read-only
    readonly_fields = ('submitted_at',)
    
    # Optional: Fieldsets for better grouping in detail view
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'email', 'phone_number', 'date_of_birth', 'gender', 'nationality')
        }),
        ('Passport Information', {
            'fields': ('passport_number', 'passport_issue_date', 'passport_expiry_date', 'passport_copy')
        }),
        ('Visa Information', {
            'fields': ('visa_type', 'intended_travel_date', 'travel_purpose')
        }),
        ('Address', {
            'fields': ('address_line1', 'address_line2', 'city', 'state', 'postal_code', 'country')
        }),
        ('Timestamps', {
            'fields': ('submitted_at',)
        }),
    )


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "interest", "created_at")
    search_fields = ("name", "email", "phone", "interest")
    list_filter = ("interest", "created_at")
    ordering = ("-created_at",)


@admin.register(VisaEnquiry)
class VisaEnquiryAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "phone", "service", "destination_country", "created_at")
    search_fields = ("full_name", "email", "phone", "service", "destination_country")
    list_filter = ("service", "destination_country", "created_at")
    ordering = ("-created_at",)