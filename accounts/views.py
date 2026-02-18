from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# 🔐 LOGIN
def login_view(request):

    if request.user.is_authenticated:
        return redirect('/dashboard/')

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('/dashboard/')
        else:
            return render(request, "accounts/login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "accounts/login.html")


# 🚪 LOGOUT
@login_required
def logout_view(request):
    logout(request)
    return redirect('/login/')


# 🎯 DASHBOARD ROUTER
@login_required
def dashboard_redirect(request):

    role = request.user.role

    if role == 'admin':
        return redirect('/admin/')

    elif role == 'reception':
        return redirect('/reception-dashboard/')

    elif role == 'kitchen':
        return redirect('/kitchen-dashboard/')

    elif role == 'manager':
        return redirect('/manager-dashboard/')

    # ✅ If role is empty → send to admin (safe default)
    return redirect('/admin/')
