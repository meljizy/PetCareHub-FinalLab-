from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages

from .models import (
    Pet,
    PetType,
    Task,
    CareTip,
    Feedback,
    ServiceBooking,
    Notification
)

from .forms import (
    PetForm,
    TaskForm,
    FeedbackForm,
    ServiceBookingForm
)

# ==================================================
# HOME
# ==================================================
def home(request):
    feedbacks = Feedback.objects.select_related(
        'user', 'pet'
    ).order_by('-id')

    return render(request, "app/home.html", {
        "feedbacks": feedbacks
    })


# ==================================================
# SERVICES
# ==================================================
def services(request):
    return render(request, "app/services.html")


@login_required
def book_service(request, service_type):
    service_names = {
        'pet-walking': 'Pet Walking',
        'pet-training': 'Pet Training',
        'pet-grooming': 'Pet Grooming',
        'veterinary': 'Veterinary',
    }

    service_name = service_names.get(service_type, 'Service')

    if not Pet.objects.filter(owner=request.user).exists():
        messages.warning(
            request,
            "Please add a pet first before booking a service."
        )
        return redirect("add_pet")

    if request.method == "POST":
        form = ServiceBookingForm(request.POST, user=request.user)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.service = service_type
            booking.save()

            Task.objects.create(
                pet=booking.pet,
                name=f"{booking.get_service_display()} Service",
                date=booking.date,
                time=booking.time,
                notes=booking.notes
            )

            messages.success(
                request,
                f"{service_name} booked successfully!"
            )
            return redirect("my_pets")
    else:
        form = ServiceBookingForm(user=request.user)

    return render(request, "app/book_service.html", {
        "form": form,
        "service_name": service_name,
        "service_type": service_type
    })


# ==================================================
# PET TYPES & CARE TIPS
# ==================================================
def pet_type(request):
    pet_types = PetType.objects.all()
    return render(request, "app/pet_type.html", {
        "pet_types": pet_types
    })


def care_tips(request):
    pet_types = PetType.objects.prefetch_related("care_tips")
    return render(request, "app/care_tips.html", {
        "pet_types": pet_types
    })


# ==================================================
# MY PETS
# ==================================================
@login_required
def my_pets(request):
    pets = Pet.objects.filter(
        owner=request.user
    ).prefetch_related("tasks")

    return render(request, "app/my_pets.html", {
        "pets": pets
    })


@login_required
def add_pet(request):
    if request.method == "POST":
        form = PetForm(request.POST)
        if form.is_valid():
            pet = form.save(commit=False)
            pet.owner = request.user
            pet.save()
            messages.success(request, "Pet added successfully!")
            return redirect("services")
    else:
        form = PetForm()

    return render(request, "app/add_pet.html", {
        "form": form
    })


@login_required
def edit_pet(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id, owner=request.user)

    if request.method == "POST":
        form = PetForm(request.POST, instance=pet)
        if form.is_valid():
            form.save()
            messages.success(request, "Pet updated successfully!")
            return redirect("my_pets")
    else:
        form = PetForm(instance=pet)

    return render(request, "app/edit_pet.html", {
        "form": form,
        "pet": pet
    })


@login_required
def delete_pet(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id, owner=request.user)
    pet.delete()
    messages.success(request, "Pet deleted successfully.")
    return redirect("my_pets")



@login_required
def add_feedback(request):
    feedbacks = Feedback.objects.select_related('user').order_by('-id')

    if request.method == "POST":
        comment = request.POST.get("comment")

        if not comment:
            messages.error(request, "Please write your feedback.")
            return redirect("add_feedback")

        Feedback.objects.create(
            user=request.user,
            content=comment
        )

        messages.success(request, "Feedback submitted successfully!")
        return redirect("add_feedback")

    return render(request, "app/add_feedback.html", {
        "feedbacks": feedbacks
    })

# ==================================================
# AUTHENTICATION
# ==================================================
def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect("home")
    else:
        form = AuthenticationForm()

    return render(request, "app/login.html", {
        "form": form
    })


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            login(request, form.save())
            return redirect("home")
    else:
        form = UserCreationForm()

    return render(request, "app/signup.html", {
        "form": form
    })


@login_required
def logout_view(request):
    logout(request)
    return redirect("home")


# ==================================================
# ADMIN DASHBOARD
# ==================================================
@staff_member_required
def admin_dashboard(request):
    tasks = Task.objects.filter(
        completed=False
    ).select_related("pet", "pet__owner").order_by("date", "time")

    return render(request, "app/admin_dashboard.html", {
        "tasks": tasks
    })


@staff_member_required
def mark_task_complete(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = True
    task.save()

    Notification.objects.create(
        user=task.pet.owner,
        message=f"{task.name} for {task.pet.name} is completed ✅"
    )

    messages.success(request, "Task marked as completed.")
    return redirect("admin_dashboard")


@staff_member_required
def add_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("admin_dashboard")
    else:
        form = TaskForm()

    return render(request, "app/add_task.html", {
        "form": form
    })


@staff_member_required
def update_booking_status(request, booking_id, status):
    booking = get_object_or_404(ServiceBooking, id=booking_id)

    if status in ["accepted", "rejected"]:
        booking.status = status
        booking.save()

    return redirect("admin_dashboard")
