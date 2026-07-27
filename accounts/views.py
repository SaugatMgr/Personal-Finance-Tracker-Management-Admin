#class based view
from django.contrib.auth.views import LoginView, LogoutView

from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.conf import settings
from django.contrib.auth import views as auth_views

from accounts.forms import CustomUserCreationForm


class UserLoginView(LoginView):
    template_name = "accounts/signin.html"
    redirect_authenticated_user = True
    next_page = reverse_lazy("home")

    def form_valid(self, form):
        if self.request.POST.get("remember"):
            self.request.session.set_expiry(settings.SESSION_COOKIE_AGE)
        else:
            self.request.session.set_expiry(0)

        return super().form_valid(form)



class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("login")

class UserLogoutView(LogoutView):
    
    next_page = reverse_lazy("login")

class UserPasswordResetView(auth_views.PasswordResetView):
    template_name = "accounts/password_reset.html"
    success_url = reverse_lazy("password_reset_done")

class UserPasswordResetDoneView(auth_views.PasswordResetDoneView):
    template_name = "accounts/password_reset_done.html"

class UserPasswordResetConfirmView(auth_views.PasswordResetConfirmView):
    template_name = "accounts/password_reset_confirm.html"
    success_url = reverse_lazy("password_reset_complete")

class UserPasswordResetCompleteView(auth_views.PasswordResetCompleteView):
    template_name = "accounts/password_reset_complete.html"



#FUnction based view
# from django.shortcuts import render, redirect
# from django.contrib.auth import authenticate, login
# from django.contrib.auth.models import User
# from django.contrib.auth import login as auth_login



# def login_view(request):

   
#     if request.method == "POST":

        
#         username = request.POST["username"]

      
#         password = request.POST["password"]


      
#         user = authenticate(
#             request,
#             username=username,
#             password=password
#         )


#         # If user exists
#         if user is not None:

#             # Create login session
#             auth_login(request, user)


#             # Redirect after successful login
#             return redirect("home")


#         else:

#             # Invalid username/password
#             return render(
#                 request,
#                 "accounts/signin.html",
#                 {
#                     "error": "Invalid username or password"
#                 }
#             )


   
#     return render(request, "accounts/signin.html")




# def register(request):

#     if request.method=="POST":

#         username=request.POST["username"]

#         email=request.POST["email"]

#         password=request.POST["password"]


#         user= User.objects.create_user(
#             username=username,
#             email=email,
#             password=password
#         )


#         user.save()


#         return redirect("login")


#     return render(request,"accounts/register.html")