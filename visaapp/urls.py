from django.urls import path
from .views import home, apply, study_visa, work_visa, pr_migration, family_visa, tourist_visa
from .views import visa_appeals, quick_enquiry, privacy_policy, ircc_pr_pathways, uk_visa_salary_update
from .views import australia_migration_plan, our_services, our_process, testimonials, blog, terms_conditions
from .views import faq, site_map, visitor_visa_usa, uk_spouse_visa_en, financial_guidance, career_counseling
from .views import success_stories, contact, about_us

urlpatterns = [
    path('', home, name='home'),
    path('apply/', apply, name='apply'),
    path('study-visa/', study_visa, name='study_visa'),
    path('work-visa/', work_visa, name='work_visa'),
    path('pr-migration/', pr_migration, name='pr_migration'),
    path('family-visa/', family_visa, name='family_visa'),
    path('tourist-visa/', tourist_visa, name='tourist_visa'),
    path('visa-appeals/', visa_appeals, name='visa_appeals'),
    path('quick-enquiry/', quick_enquiry, name='quick_enquiry'),
    path('privacy-policy/', privacy_policy, name='privacy_policy'),
    path('news/ircc-pr-pathways/', ircc_pr_pathways, name='ircc_pr_pathways'),
    path('news/uk-visa-salary-update/', uk_visa_salary_update, name='uk_visa_salary_update'),
    path('australia-migration-plan.html/', australia_migration_plan, name='australia_migration_plan'),
    path('our-services/', our_services, name='our_services'), 
    path('our-process/', our_process, name='our_process'),
    path('testimonials/', testimonials, name='testimonials'),
    path('blog/', blog, name='blog'),
    path('terms-and-conditions/', terms_conditions, name='terms_conditions'),
    path('faq/', faq, name='faq'),
    path('site-map/', site_map, name='site_map'),
    path('visitor-visa-usa/', visitor_visa_usa, name='visitor_visa_usa'),
    path('uk-spouse-visa-en/', uk_spouse_visa_en, name='uk_spouse_visa_en'),
    path('financial-guidance/', financial_guidance, name='financial_guidance'),
    path('career-counseling/', career_counseling, name='career_counseling'),
    path('success-stories/', success_stories, name='success_stories'),
    path('contact/', contact, name='contact'),
    path('about-us/', about_us, name='about_us'),
    
    ]