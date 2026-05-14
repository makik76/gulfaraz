from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Project, Skill, Testimonial, SiteSettings
from .forms import ContactForm


def get_site_settings():
    """Get or create default site settings"""
    settings = SiteSettings.objects.first()
    if not settings:
        settings = SiteSettings.objects.create(
            name="GUL FARAZ",
            title="AutoCAD Designer & CAD Drafter",
            bio="Professional AutoCAD designer with expertise in architectural drawings, mechanical designs, and 3D modeling. Delivering precise and detailed technical drawings for over 5 years.",
            email="gulfaraz@gmail.com",
            phone="+92 348 7048770",
            location="Pakistan",
            years_experience=5,
            projects_completed=100,
            happy_clients=50
        )
    return settings


def home(request):
    """Home page view"""
    context = {
        'settings': get_site_settings(),
        'featured_projects': Project.objects.filter(is_featured=True)[:6],
        'skills': Skill.objects.all()[:8],
        'testimonials': Testimonial.objects.filter(is_active=True)[:3],
    }
    return render(request, 'portfolio/home.html', context)


def about(request):
    """About page view"""
    context = {
        'settings': get_site_settings(),
        'skills': Skill.objects.all(),
    }
    return render(request, 'portfolio/about.html', context)


def skills(request):
    """Skills page view"""
    context = {
        'settings': get_site_settings(),
        'skills': Skill.objects.all(),
    }
    return render(request, 'portfolio/skills.html', context)


def works(request):
    """Works/Portfolio page view"""
    context = {
        'settings': get_site_settings(),
        'projects': Project.objects.all(),
        'featured_projects': Project.objects.filter(is_featured=True),
    }
    return render(request, 'portfolio/works.html', context)


def projects(request):
    """Projects page view"""
    category = request.GET.get('category', None)
    projects_list = Project.objects.all()
    
    if category:
        projects_list = projects_list.filter(category=category)
    
    context = {
        'settings': get_site_settings(),
        'projects': projects_list,
        'categories': Project._meta.get_field('category').choices,
        'current_category': category,
    }
    return render(request, 'portfolio/projects.html', context)


def contact(request):
    """Contact page view"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Your message has been sent successfully.')
            return redirect('portfolio:contact')
    else:
        form = ContactForm()
    
    context = {
        'settings': get_site_settings(),
        'form': form,
    }
    return render(request, 'portfolio/contact.html', context)
