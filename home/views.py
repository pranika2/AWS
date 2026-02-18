from django.shortcuts import render
from psutil import users
from .forms import UserAddForm
from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
from .forms import UserAddForm, UserUpdateForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .decorators import admin_only
from .models import CustomUser

@admin_only
def index(request):
    return render(request, 'index.html')

def admin_index(request):
    

    context = {
        
    }
    return render(request,"admin/index.html",context)

def service_hub_index(request):
    

    context = {
        
    }
    return render(request,"service/index.html",context)


def signin(request):
    if request.method == "POST":
        uname = request.POST.get('uname')
        pswd = request.POST.get('pswd')
        user = authenticate(request, username = uname, password = pswd)
        if user is not None:
            login(request, user)
            return redirect("index")
        else:
            messages.error(request,"Username or password incorrect")
            return redirect("signin")
        print(uname, pswd,"-------------------------------------------")
    return render(request, 'login.html')


def signup(request):
    form = UserAddForm()
    if request.method == "POST":
        form = UserAddForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"User Registered Success....")
            return redirect("signin")
        else:
            messages.error(request,form.errors)
            return redirect("signup")
        
    context = {
        "form":form
    }
    return render(request,'register.html',context)

def signout(request):
    logout(request)
    return redirect("index")


def volunteer_admin(request):
    form = UserAddForm()
    merchant =  CustomUser.objects.filter(role = "service_hub")

    if request.method == "POST":
        form = UserAddForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.role = "service_hub"
            user.save()
            messages.success(request,"Service Hub Saved.....")
            return redirect("volunteer_admin")

    context = {
        "form":form,
        "merchant":merchant
    }
    return render(request,"admin/volunteer.html",context)

def delete_volunteer(request, pk):
    # user = CustomUser.objects.get(id = pk)
    user = get_object_or_404(CustomUser, id= pk)
    user.delete()
    messages.success(request,"Service hub deleted")
    return redirect("volunteer_admin")


def edit_volunteer(request,pk):
    user = get_object_or_404(CustomUser, id = pk)
    form = UserUpdateForm(instance = user)
    if request.method == "POST":
        form = UserUpdateForm(request.POST, instance = user)
        if form.is_valid():
            form.save()
            messages.success(request,"Service Hub Updated..")
            return redirect("volunteer_admin")

    context = {
        "form":form
    }
    return render(request,"admin/edit_volunteer.html",context)



def user_admin(request):
    form = UserAddForm()
    merchant =  CustomUser.objects.filter(role = "user")

    if request.method == "POST":
        form = UserAddForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.role = "user"
            user.save()
            messages.success(request,"user Saved.....")
            return redirect("user_admin")

    context = {
        "form":form,
        "merchant":merchant
    }
    return render(request,"admin/user.html",context)

def delete_user(request, pk):
    # user = CustomUser.objects.get(id = pk)
    user = get_object_or_404(CustomUser, id= pk)
    user.delete()
    messages.success(request,"user deleted")
    return redirect("user_admin")


def edit_user(request,pk):
    user = get_object_or_404(CustomUser, id = pk)
    form = UserUpdateForm(instance = user)
    if request.method == "POST":
        form = UserUpdateForm(request.POST, instance = user)
        if form.is_valid():
            form.save()
            messages.success(request,"user Updated..")
            return redirect("user_admin")

    context = {
        "form":form
    }
    return render(request,"admin/edit_user.html",context)



# usersssssssssssssssssssssssssssssssssssssssssssssss

import re

def preprocess_response(text):
    """
    Preprocess the response to handle markdown-like syntax.
    Converts:
    - ***text*** to <b><i>text</i></b> (bold + italic)
    - **text** to <b>text</b> (bold)
    - *text* to <i>text</i> (italic)
    - Newlines (\n) to <br> for line breaks
    """
    # Handle ***text*** (bold + italic)
    text = re.sub(r"\*\*\*(.*?)\*\*\*", r"<b><i>\1</i></b>", text)

    # Handle **text** (bold)
    text = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", text)

    # Handle *text* (italic)
    text = re.sub(r"\*(.*?)\*", r"<i>\1</i>", text)

    # Convert newline characters (\n) to <br>
    text = text.replace("\n", "<br>")

    return text
# 
import google.generativeai as genai
def ai_chat(request):
    val = " "
    if request.method == "POST":

        ask = request.POST["prompt"]
        prompt = f"find out the problem of my vehicle give solutions for it below is the problem of vehicle {ask}"

        genai.configure(api_key="YOUR_API_KEY")
        model = genai.GenerativeModel("gemini-1.5-flash-latest")
        response = model.generate_content(prompt)

        print(response.text)
        val = preprocess_response(response.text)
        print(val)

    return render(request, 'ai_chat.html', {"val":val})


from .forms import ServiceForm
from .models import Service, ServiceBooking
def service_update(request):
    services = Service.objects.filter(user = request.user)
    form = ServiceForm()
    if request.method == "POST":
        form = ServiceForm(request.POST)
        if form.is_valid():
            service = form.save(commit=False)
            service.user = request.user
            service.save()
            messages.success(request, "Service updated successfully.")
            return redirect("service_update")
        else:
            messages.error(request, form.errors)

    context = {
        "form": form,
        "services":services
    }
    return render(request, "service/service_update.html", context)


def edit_service(request, pk):
    service = get_object_or_404(Service, id=pk)
    form = ServiceForm(instance=service)
    if request.method == "POST":
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            messages.success(request, "Service updated successfully.")
            return redirect("service_update")
        else:
            messages.error(request, form.errors)

    context = {
        "form": form,
        "service": service
    }
    return render(request, "service/edit_service.html", context)


def delete_service(request, pk):
    service = get_object_or_404(Service, id=pk)
    service.delete()
    messages.success(request, "Service deleted successfully.")
    return redirect("service_update")


def book_service(request):
    services = Service.objects.all()
    
        
    context = {
        "services": services
    }
    return render(request, "bookservice.html", context)

def book_service_action(request, pk):
    service = get_object_or_404(Service, id = pk)

    if request.method == "POST":
        service_date   = request.POST["service_date"]
        description = request.POST["dis"]
        booking = ServiceBooking.objects.create(service_center = service, user = request.user, service_date = service_date, description = description )
        booking.save()
        messages.success(request, "Service booked successfully.")
        return redirect("my_booking")
    
def my_booking(request):
    bookings = ServiceBooking.objects.filter(user=request.user)
    
    context = {
        "bookings": bookings
    }
    return render(request, "my_booking.html", context)

def service_booking(request):
    service_bookings = ServiceBooking.objects.filter(service_center__user = request.user)
    context = {
        "service_bookings":service_bookings
    }
    return render(request,"service/service_booking.html",context)


def approve_booking(request, pk):
    booking = get_object_or_404(ServiceBooking, id=pk)
    if request.method == "POST":
        booking.status = "approved"
        booking.save()
        messages.success(request, "Booking approved successfully.")
    return redirect("service_booking")

def complete_booking(request, pk):
    booking = get_object_or_404(ServiceBooking, id=pk)
    if request.method == "POST":
        booking.status = "completed"
        booking.completion = True
        booking.save()
        messages.success(request, "Booking completed successfully.")
    return redirect("service_booking")