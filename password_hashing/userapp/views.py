from django.shortcuts import render,redirect
from userapp.models import Student
from django.contrib.auth.hashers import make_password,check_password
from django.http import HttpResponse
def signup(request):
    if request.method == "POST":
        username = request.POST.get("a")
        email = request.POST.get("b")
        password = request.POST.get("c")
        hashed_password = make_password(password)
        Student.objects.create(
            username = username,
            email = email,
            password = hashed_password
        )
        return redirect("signup_link")
    return render(request,"userapp/signup.html")

def login(request):
    if request.method == "POST":
        email = request.POST.get("a")
        password = request.POST.get("b")

        try :
            user = Student.objects.get(email = email)

            if check_password(password,user.password):
                return HttpResponse("welcome")
            else:
                return HttpResponse("invalid credentials")
        except Student.DoesNotExist:
            return HttpResponse("Email not found")
        except Student.MultipleObjectsReturned:
            return HttpResponse("Multiple email are found")
        except Exception as e:
            return HttpResponse(e)
    return render(request,"userapp/login.html" )
  