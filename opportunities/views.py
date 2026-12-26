from django.shortcuts import render

from accounts.models import Profile
from .models import Category, Opportunity


def home(request):
    latest = (
        Opportunity.objects.select_related("category", "organization")
        .order_by("-created_at")[:3]
    )
    context = {
        "latest": latest,
        "opportunity_count": Opportunity.objects.count(),
        "category_count": Category.objects.count(),
        "volunteer_count": Profile.objects.filter(role="volunteer").count(),
    }
    return render(request, "home.html", context)