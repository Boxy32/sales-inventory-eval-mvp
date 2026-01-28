import json

from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from django.utils.safestring import mark_safe


def landing(request):
    # Make "/" behave like the final flow:
    # - logged in -> dashboard (2nd screenshot)
    # - logged out -> login (or user can go to signup)
    if request.user.is_authenticated:
        return redirect("dashboard")
    return redirect("login")


@login_required
def dashboard(request):
    # Provide safe dummy data so the exact dashboard + charts can render
    categories = ["Category A", "Category B", "Category C"]
    category_counts = [12, 7, 4]
    sale_dates_labels = ["Week 1", "Week 2", "Week 3", "Week 4"]
    sale_dates_values = [1500, 2100, 1800, 2600]

    context = {
        "total_items": 23,
        "profiles_count": 5,
        "delivery": {"count": 2},
        "sales": {"count": 12},
        "categories": mark_safe(json.dumps(categories)),
        "category_counts": mark_safe(json.dumps(category_counts)),
        "sale_dates_labels": mark_safe(json.dumps(sale_dates_labels)),
        "sale_dates_values": mark_safe(json.dumps(sale_dates_values)),
    }
    return render(request, "store/dashboard.html", context)


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Log the user in immediately after signup and send to dashboard
            auth_login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    # Add simple placeholders so fields are clearer
    form.fields["username"].widget.attrs.setdefault("placeholder", "Username")
    form.fields["password1"].widget.attrs.setdefault("placeholder", "Password")
    form.fields["password2"].widget.attrs.setdefault("placeholder", "Confirm password")
    return render(request, "accounts/register.html", {"form": form})
