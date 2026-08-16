from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import Profile


def home_profile(request):
    profile = Profile.objects.first()
    links = profile.links.filter(is_active=True) if profile else []
    return render(request, 'taplink/main.html', {
        'title': 'AskarBaybekov',
        'profile': profile,
        'links': links,
    })


def public_profile(request, slug):
    profile = get_object_or_404(Profile, slug=slug)
    links = profile.links.filter(is_active=True)
    return render(request, 'taplink/main.html', {
        'profile': profile,
        'links': links,
    })
