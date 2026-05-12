from django.shortcuts import render, redirect
from app01.forms import ContactUsForm
from app01.utils import EmailService
from .models import HeroSection, Client, FAQ, Testimonial


def home(request):
    hero_section = HeroSection.objects.first()  # Fetch the first HeroSection object
    clients = Client.objects.all()  # Fetch all Client objects
    faqs = FAQ.objects.all()  # Fetch all FAQ objects
    testimonials = Testimonial.objects.all()

    # Add stars to each testimonial based on the rating
    for testimonial in testimonials:
        testimonial.stars = range(testimonial.rating)

    return render(request, 'index.html', {
        'hero_section': hero_section,
        'clients': clients,
        'faqs': faqs,
        'testimonials': testimonials
    })



def add_contact_us(request):
    if request.method == 'POST':
        form = ContactUsForm(request.POST)
        if form.is_valid:
            c =form.save()
            print('sendmessage.....')
            EmailService.send_contact_form_emails(
                contact=c
            )
    return redirect('Message sent')


def courses(request):
    return render(request, 'courses.html')