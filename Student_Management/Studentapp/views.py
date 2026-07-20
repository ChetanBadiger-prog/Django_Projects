from django.shortcuts import render,redirect
from Studentapp.models import Student

def Signup(request):
    if request.method=="POST":
        studentname = request.POST.get("a") 
        email = request.POST.get("b")
        mobile = request.POST.get("c")
        password = request.POST.get("d")

        Student.objects.create(
            studentname = studentname,
            email = email,
            mobile = mobile,
            password = password
        )
        return redirect("signup_link")
    return render(request, "Studentapp/Signup.html")
