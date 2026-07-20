from django.shortcuts import render,redirect
from User_app.models import User, product


def signup_view(request):
    if request.method=="POST":
        username = request.POST.get("a")
        email = request.POST.get("b")
        mobile = request.POST.get("c")
        password = request.POST.get("d")

        User.objects.create(
            username = username,
            email = email,
            mobile = mobile,
            password = password
        )
        return redirect("signup_link")
    return render(request, 'User_app/SignUp.html')

def uploadProduct(request):
    if request.method=="POST":
        product_name = request.POST.get("a")
        product_image = request.FILES.get("b")

        product.objects.create(
            name=product_name,
            product_image=product_image
        )
        return redirect("product_link")
    return render(request,"User_app/products.html")

def fetchProducts(request):
    a = product.objects.all()
    return render(request,"User_app/product_list.html",{"products":a})