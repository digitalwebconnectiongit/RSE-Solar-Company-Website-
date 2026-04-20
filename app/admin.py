from django.contrib import admin

from .models import Blogs, Comments,UserComments

# Register your models here.


admin.site.register(Blogs)
admin.site.register(Comments)
admin.site.register(UserComments)

