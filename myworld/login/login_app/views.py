from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login, logout

def register_view(request):
    form = UserCreationForm()

    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        intial_date={"username":"","password1":"","password2":""}
        form=UserCreationForm(initial=intial_date)

    return render(request, "auth/register.html", {"form": form})
def login_view(request):
    

    if request.method == "POST":
        form = AuthenticationForm(request,data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("dashboard")
    else:
        intial_date={"username":"","password":"",}
        form=AuthenticationForm(initial=intial_date)

    return render(request, "auth/login.html", {"form": form})
def dashboard_view(request):
    return render(request,"dashboard.html")
def logout_view(request):
    logout(request)
    return redirect("login")
        