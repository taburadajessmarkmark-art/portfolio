from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import Skill, Project, Certificate, ContactMessage
from .forms import ContactForm


def home(request):
    skills = Skill.objects.all()
    featured_projects = Project.objects.filter(featured=True)[:3]
    certificates = Certificate.objects.all()

    context = {
        'skills': skills,
        'featured_projects': featured_projects,
        'certificates': certificates,
    }
    return render(request, 'portfolio/home.html', context)


def about(request):
    return render(request, 'portfolio/about.html')


def projects(request):
    all_projects = Project.objects.all()
    return render(request, 'portfolio/projects.html', {'projects': all_projects})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Message sent successfully!'})
            messages.success(request, 'Thank you! Your message has been sent.')
            return redirect('contact')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    else:
        form = ContactForm()

    return render(request, 'portfolio/contact.html', {'form': form})
