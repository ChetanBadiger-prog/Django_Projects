from django.shortcuts import render

def home(request):
    return render(request,"facebook/index.html")

# from django.http import JsonResponse

# def  user(request):
#     a = {
#         "name" : "chethan",
#         "age" : 22
#     }
#     return JsonResponse(a)