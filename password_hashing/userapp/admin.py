from django.contrib import admin
from userapp.models import User, UserProfile, catagory, Product

admin.site.register(User)
admin.site.register(UserProfile)
admin.site.register(catagory)
admin.site.register(Product)