#class based view
from django.contrib.auth.views import LoginView, LogoutView

from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy


class UserLoginView(LoginView):
    template_name = "accounts/signin.html"
    redirect_authenticated_user = True
    next_page = reverse_lazy("home")



class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("login")

class UserLogoutView(LogoutView):
    
    next_page = reverse_lazy("login")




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