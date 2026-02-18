from django.urls import path
from .import views

urlpatterns = [
    path("index", views.index, name="index"),
    path("admin/", views.admin_index, name="admin_index"),
    path("service/", views.service_hub_index, name="service_hub_index"),
    path("", views.signin, name="signin"),
    path("signup", views.signup, name="signup"),
    path("signout", views.signout, name="signout"),
    path("volunteer_admin/", views.volunteer_admin, name="volunteer_admin"),
    path("delete_volunteer/<int:pk>/", views.delete_volunteer, name="delete_volunteer"),
    path("edit_volunteer/<int:pk>/", views.edit_volunteer, name="edit_volunteer"),
    path("user_admin/", views.user_admin, name="user_admin"),
    path("delete_user/<int:pk>/", views.delete_user, name="delete_user"),
    path("edit_user/<int:pk>/", views.edit_user, name="edit_user"),

    path("ai_chat", views.ai_chat, name="ai_chat"),

    path("service_update",views.service_update,name="service_update"),
    path("edit_service/<int:pk>/", views.edit_service, name="edit_service"),
    path("delete_service/<int:pk>/", views.delete_service, name="delete_service"),
    path("book_service/", views.book_service, name="book_service"),
    path("book_service_action/<int:pk>",views.book_service_action,name="book_service_action"),
    path("my_booking",views.my_booking,name="my_booking"),
    path("service_booking",views.service_booking, name="service_booking"),

    path("approve_booking/<int:pk>/", views.approve_booking, name="approve_booking"),
    path("complete_booking/<int:pk>/", views.complete_booking, name="complete_booking"),

]