from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from smartcity.permissions import admin_required
from .forms import RegisterForm, LoginForm


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f"Welcome, {user.username}! Your account has been created.")
        return redirect('dashboard:index')
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        messages.success(request, f"Welcome back, {user.username}!")
        return redirect(request.GET.get('next', 'dashboard:index'))
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    if not request.user.is_authenticated:
        return redirect('accounts:login')
    if request.method == 'POST':
        logout(request)
        messages.info(request, "You have been logged out.")
        return redirect('accounts:login')
    return render(request, 'accounts/logout_confirm.html')


# ── User Management (admin only) ──────────────────────────────────────────────

@admin_required
def user_list(request):
    users = User.objects.all().order_by('username')
    return render(request, 'accounts/user_list.html', {'users': users})


@admin_required
def user_toggle_role(request, pk):
    """Promote a regular user to admin or demote an admin to regular user."""
    if request.method != 'POST':
        raise PermissionDenied
    target = get_object_or_404(User, pk=pk)
    if target == request.user:
        messages.warning(request, "You cannot change your own role.")
    elif target.is_superuser:
        messages.warning(request, "Superuser accounts cannot be changed here.")
    else:
        target.is_staff = not target.is_staff
        target.save(update_fields=['is_staff'])
        role = "Admin" if target.is_staff else "Regular User"
        messages.success(request, f"{target.username} is now a {role}.")
    return redirect('accounts:user_list')


@admin_required
def user_delete(request, pk):
    target = get_object_or_404(User, pk=pk)
    if target == request.user:
        messages.error(request, "You cannot delete your own account.")
        return redirect('accounts:user_list')
    if target.is_superuser:
        messages.error(request, "Superuser accounts cannot be deleted here.")
        return redirect('accounts:user_list')
    if request.method == 'POST':
        target.delete()
        messages.success(request, f"User {target.username} deleted.")
        return redirect('accounts:user_list')
    return render(request, 'accounts/user_confirm_delete.html', {'target': target})
