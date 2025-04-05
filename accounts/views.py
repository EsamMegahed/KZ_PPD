from django.shortcuts import render
from .forms import UserCreateForm
from django.http import HttpResponseRedirect
from django.shortcuts import redirect, render
from django.urls import reverse
from django.contrib.auth import get_user_model
# Create your views here.

User = get_user_model()
def home(request):
    context = {}
    return render(request, "registration/accounts_base.html", context)


def user_create(request):
    if request.method == 'POST':
        user_form = UserCreateForm(request.POST)
        if user_form.is_valid():
            user = user_form.save(commit=False)
            user.serial_number = User.generate_unique_serial_number
            # return redirect(reverse("dashboard:dashboard_user_details", args=[user.id]))
    else:
        user_form = UserCreateForm()

    context ={'user_form':user_form}
    return render(request, "registration/register.html", context)