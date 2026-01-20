from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    # USER
    path("services/", views.services, name="services"),
    path("services/book/<str:service_type>/", views.book_service, name="book_service"),
    path("pets/", views.pet_type, name="pet_type"),
    path("care-tips/", views.care_tips, name="care_tips"),
    path("my-pets/", views.my_pets, name="my_pets"),
    path("add-pet/", views.add_pet, name="add_pet"),
    path("edit-pet/<int:pet_id>/", views.edit_pet, name="edit_pet"),
    path("delete-pet/<int:pet_id>/", views.delete_pet, name="delete_pet"),
    path("add-feedback/", views.add_feedback, name="add_feedback"),

    # AUTH
    path("login/", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("logout/", views.logout_view, name="logout"),

    # STAFF / ADMIN DASHBOARD (CUSTOM)
    path("staff/dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("staff/task/complete/<int:task_id>/", views.mark_task_complete, name="mark_task_complete"),
    path("staff/task/add/", views.add_task, name="add_task"),

    # BOOKING STATUS
    path(
        "staff/booking/<int:booking_id>/<str:status>/",
        views.update_booking_status,
        name="update_booking_status"
    ),
]
