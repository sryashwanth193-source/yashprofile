from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import ContactForm
from .models import Profile, Skill, Project, Experience, Education, Certification


def home(request):
    context = {
        "profile": Profile.objects.first(),
        "skills": Skill.objects.all(),
        "projects": Project.objects.all(),
        "experiences": Experience.objects.all(),
        "education_list": Education.objects.all(),
        "certifications": Certification.objects.all(),
        "contact_form": ContactForm(),
    }
    return render(request, "portfolio/home.html", context)


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your message has been sent.")
        else:
            messages.error(request, "Please check the form and try again.")
    return redirect("home")
