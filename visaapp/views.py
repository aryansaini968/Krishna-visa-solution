# visaapp/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from .models import ContactInquiry
from .models import VisaEnquiry

# Import your Enquiry model and EnquiryForm.
# If you used different names/locations, update the import paths.
from .models import Enquiry, Service, Testimonial
from .forms import EnquiryForm

def home(request):
    services = Service.objects.filter(active=True)[:6]
    testimonials = Testimonial.objects.all()[:6]
    
    form = EnquiryForm()  # This is correct

    context = {
        'services': services,
        'testimonials': testimonials,
        'form': form,
    }
    return render(request, 'visaapp/home.html', context)

@require_http_methods(["GET", "POST"])
def apply(request):

    if request.method == 'POST':
        form = EnquiryForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()   # Direct save — correct

            messages.success(
                request,
                "Thank you! Your visa enquiry has been submitted successfully."
            )

            return redirect('home')

        else:
            messages.error(request, "Please correct the errors below.")

    else:
        form = EnquiryForm()   # GET request

    return render(
        request,
        'visaapp/apply.html',
        {'form': form}
    )

# Study Visa Page
def study_visa(request):
    return render(request, 'visaapp/study_visa.html')

# Work Visa Page View
def work_visa(request):
    return render(request, 'visaapp/work_visa.html')

def pr_migration(request):
    return render(request, 'visaapp/pr_migration.html')

def family_visa(request):
    return render(request, 'visaapp/family_visa.html')

def tourist_visa(request):
    return render(request, 'visaapp/tourist_visa.html')

def visa_appeals(request):
    return render(request, 'visaapp/visa_appeals.html')

def quick_enquiry(request):
    """
    Render the Quick Enquiry page.
    If you plan to handle AJAX submission, you can return JSON here.
    """
    if request.method == "POST":
        # Extract form data from POST request
        name = request.POST.get("fullName")
        email = request.POST.get("email")
        phone = request.POST.get("phoneNumber")
        visa_type = request.POST.get("visaType")
        query = request.POST.get("queryDetails")

        # Here you can save the enquiry to a database or send an email
        # Example: print to console for now
        print("New Quick Enquiry Received:")
        print(f"Name: {name}, Email: {email}, Phone: {phone}, Visa Type: {visa_type}, Query: {query}")

        # Return JSON response if using AJAX
        return JsonResponse({"status": "success", "message": f"Thank you {name}, your enquiry has been received!"})

    # For GET request, just render the template
    return render(request, "visaapp/quick_enquiry.html")



def privacy_policy(request):
    """
    View to render the Privacy Policy page.
    """
    return render(request, 'visaapp/privacy_policy.html')


def ircc_pr_pathways(request):
    """
    View to display the Canada PR Pathways news article.
    """
    return render(request, 'visaapp/ircc_pr_pathways.html')

def uk_visa_salary_update(request):
    """
    View to render the UK Skilled Worker Visa Salary Threshold Changes page.
    """
    return render(request, 'visaapp/uk_visa_salary_update.html')


def australia_migration_plan(request):
    """
    View to render Australia's Migration Planning Levels 2025-26 article page.
    """
    return render(request, 'visaapp/australia_migration_plan.html')


def our_services(request):
    """
    View to render the 'Our Expert Services' page.
    """
    return render(request, 'visaapp/our_services.html')

def our_process(request):
    """
    View to render the 'Our 5-Step Process' page.
    """
    return render(request, 'visaapp/our_process.html')


def testimonials(request):
    """
    View to render the Testimonials (Success Stories) page.
    """
    return render(request, 'visaapp/testimonials.html')


def blog(request):
    """
    View to render the Blog page showing latest visa and immigration updates.
    """
    return render(request, 'visaapp/blog.html')

def terms_conditions(request):
    return render(request, 'visaapp/terms_and_conditions.html')

def faq(request):
    return render(request, 'visaapp/faq.html')

def site_map(request):
    return render(request, 'visaapp/site_map.html')

def visitor_visa_usa(request):
    return render(request, 'visaapp/visitor_visa_usa.html')

def uk_spouse_visa_en(request):
    return render(request, 'visaapp/uk_spouse_visa_en.html')

def financial_guidance(request):
    return render(request, 'visaapp/financial_guidance.html')

def career_counseling(request):
    return render(request, 'visaapp/career_counseling.html')

def success_stories(request):
    return render(request, 'visaapp/success_stories.html')



def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        interest = request.POST.get("interest")
        message = request.POST.get("message")

        ContactInquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            interest=interest,
            message=message,
        )

        messages.success(request, "Your inquiry has been submitted successfully!")
        return redirect("career_counseling")

    return render(request, "visaapp/contact.html")

def about_us(request):
    return render(request, 'visaapp/about_us.html')


