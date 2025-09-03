# pages/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_POST
from django.utils.dateparse import parse_date

from users.models import User
from scams.models import Scam, ScamCategory


# ----- HOME -----
def home(request):
    return render(request, "pages/home.html")


# ----- USERS -----
@csrf_protect
def users_page(request):
    """Create users + list users."""
    msg = None
    error = None

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            error = "Username and password are required."
        elif User.objects.filter(username=username).exists():
            error = "That username is already taken."
        else:
            u = User(username=username, email=email)
            u.set_password(password)  # hash password
            u.save()
            msg = f"User '{username}' created."

    users = User.objects.all().order_by("id")
    return render(request, "pages/users.html", {"users": users, "msg": msg, "error": error})


@csrf_protect
def user_edit(request, user_id):
    """Edit a single user."""
    u = get_object_or_404(User, pk=user_id)
    msg = error = None

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")

        if not username:
            error = "Username is required."
        elif User.objects.exclude(pk=u.pk).filter(username=username).exists():
            error = "That username is already taken."
        else:
            u.username = username
            u.email = email
            if password:
                u.set_password(password)
            u.save()
            msg = "User updated."
            return redirect("users_page")

    return render(request, "pages/user_edit.html", {"u": u, "msg": msg, "error": error})


@csrf_protect
def user_delete(request, user_id):
    """Delete a user (POST only)."""
    if request.method == "POST":
        u = get_object_or_404(User, pk=user_id)
        u.delete()
    return redirect("users_page")


# ----- CATEGORIES -----
@csrf_protect
def categories_page(request):
    """Create categories + list categories."""
    msg = error = None

    if request.method == "POST":
        name = request.POST.get("name", "").strip()

        if not name:
            error = "Category name is required."
        elif ScamCategory.objects.filter(name=name).exists():
            error = "That category already exists."
        else:
            ScamCategory.objects.create(name=name)
            msg = f"Category '{name}' created."

    categories = ScamCategory.objects.all().order_by("id")
    return render(
        request,
        "pages/categories.html",
        {"categories": categories, "msg": msg, "error": error},
    )


@require_POST
@csrf_protect
def delete_category(request, pk):
    """Delete a category (POST only)."""
    cat = get_object_or_404(ScamCategory, pk=pk)
    cat.delete()  # through-table rows will cascade
    return redirect("categories_page")


# ----- SCAMS -----
@csrf_protect
def scams_page(request):
    """
    Create scams (inline form on the page) + list scams.
    """
    msg = error = None

    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        scam_date = request.POST.get("scam_date")  # yyyy-mm-dd or empty
        location = request.POST.get("location", "").strip()
        user_id = request.POST.get("user_id")
        category_ids = request.POST.getlist("categories")  # multiple

        if not title or not user_id:
            error = "Title and User are required."
        else:
            user = User.objects.filter(pk=user_id).first()
            if not user:
                error = "Selected user not found."
            else:
                scam = Scam.objects.create(
                    user=user,
                    title=title,
                    description=description,
                    scam_date=scam_date or None,
                    location=location,
                )
                if category_ids:
                    cats = ScamCategory.objects.filter(pk__in=category_ids)
                    scam.categories.set(cats)
                msg = f"Scam '{title}' created."

    scams = (
        Scam.objects.all()
        .select_related("user")
        .prefetch_related("categories", "comments", "likes")
        .order_by("-id")
    )
    users = User.objects.all().order_by("username")
    categories = ScamCategory.objects.all().order_by("name")

    return render(
        request,
        "pages/scams.html",
        {"scams": scams, "users": users, "categories": categories, "msg": msg, "error": error},
    )


@csrf_protect
def scam_create(request):
    """
    Optional dedicated 'Add Scam' page (if you use the + Add Scam link).
    The inline form on scams_page already creates scams—this just provides a separate form page.
    """
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        location = request.POST.get("location", "").strip()
        scam_date = request.POST.get("scam_date")  # yyyy-mm-dd or empty

        # Minimal create; extend as needed (user, description, categories)
        Scam.objects.create(
            user=None,  # set to a real user if required
            title=title,
            location=location,
            scam_date=scam_date or None,
            description="",
        )
        return redirect("scams_page")

    return render(request, "pages/scam_form.html")


@csrf_protect
def scam_edit(request, pk):
    """Edit a scam."""
    scam = get_object_or_404(Scam, pk=pk)
    categories = ScamCategory.objects.all()
    msg = error = None

    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        scam_date = parse_date(request.POST.get("scam_date") or "")
        location = request.POST.get("location", "").strip()
        cats = request.POST.getlist("categories")

        if not title:
            error = "Title is required."
        else:
            scam.title = title
            scam.description = description
            scam.scam_date = scam_date
            scam.location = location
            scam.save()
            scam.categories.set(ScamCategory.objects.filter(id__in=cats))
            return redirect("scams_page")

    return render(
        request,
        "pages/scam_edit.html",
        {"scam": scam, "categories": categories, "error": error, "msg": msg},
    )


@require_POST
@csrf_protect
def scam_delete(request, pk):
    """Delete a scam (POST only)."""
    scam = get_object_or_404(Scam, pk=pk)
    scam.delete()
    return redirect("scams_page")