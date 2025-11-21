from django.db import models

# ------------------------------
# 1. Banner / Hero Section
# ------------------------------
class Banner(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True, null=True)
    background_image = models.ImageField(upload_to='banners/')
    button_text = models.CharField(max_length=50, default="Apply Now")
    button_link = models.URLField(max_length=200, default="#")

    def __str__(self):
        return self.title


# ------------------------------
# 2. Services Section
# ------------------------------
class Service(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to='services/', blank=True, null=True)
    active = models.BooleanField(default=True)  # 👈 ye line add karo

    def __str__(self):
        return self.title


# ------------------------------
# 3. Destination Section
# ------------------------------
class Destination(models.Model):
    country_name = models.CharField(max_length=100)
    flag_image = models.ImageField(upload_to='destinations/')
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.country_name


# ------------------------------
# 4. Enquiry Form Model
# ------------------------------
class Enquiry(models.Model):
    SERVICE_CHOICES = [
        ('Study Visa', 'Study Visa'),
        ('Work Visa', 'Work Visa'),
        ('PR/Migration', 'PR/Migration'),
        ('Other', 'Other'),
    ]

    DESTINATION_CHOICES = [
        ('Canada', 'Canada'),
        ('Australia', 'Australia'),
        ('UK', 'UK'),
        ('USA', 'USA'),
        ('New Zealand', 'New Zealand'),
    ]

    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    service = models.CharField(max_length=100, choices=SERVICE_CHOICES)
    destination_country = models.CharField(max_length=100, choices=DESTINATION_CHOICES)
    message = models.TextField(blank=True, null=True)
    supporting_document = models.FileField(upload_to='documents/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.service}"


# ------------------------------
# 5. Testimonials Section
# ------------------------------
class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    message = models.TextField()
    rating = models.IntegerField(default=5, help_text="Rate between 1-5")
    client_image = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.rating}/5)"


class VisaApplication(models.Model):
    # Personal Information
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    date_of_birth = models.DateField()
    nationality = models.CharField(max_length=50)
    gender_choices = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    gender = models.CharField(max_length=1, choices=gender_choices)

    # Passport Information
    passport_number = models.CharField(max_length=20)
    passport_issue_date = models.DateField()
    passport_expiry_date = models.DateField()
    passport_copy = models.FileField(upload_to='passport_copies/')

    # Visa Information
    visa_type_choices = [
        ('Tourist', 'Tourist'),
        ('Business', 'Business'),
        ('Student', 'Student'),
        ('Other', 'Other'),
    ]
    visa_type = models.CharField(max_length=20, choices=visa_type_choices)
    intended_travel_date = models.DateField()
    travel_purpose = models.TextField()

    # Address
    address_line1 = models.CharField(max_length=255)
    address_line2 = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    postal_code = models.CharField(max_length=10)
    country = models.CharField(max_length=50)

    # Timestamp
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.visa_type}"
    

class ContactInquiry(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    interest = models.CharField(max_length=100)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Contact Inquiry"
        verbose_name_plural = "Contact Inquiries"

    def __str__(self):
        return f"{self.name} - {self.interest}"


class VisaEnquiry(models.Model):
    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    service = models.CharField(max_length=100)
    destination_country = models.CharField(max_length=100)

    message = models.TextField(blank=True, null=True)

    supporting_document = models.FileField(upload_to="enquiry_docs/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Visa Enquiry"
        verbose_name_plural = "Visa Enquiries"

    def __str__(self):
        return f"{self.full_name} - {self.service}"