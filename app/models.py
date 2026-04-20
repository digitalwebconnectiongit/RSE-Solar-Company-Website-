from django.db import models

from django.db import models
from ckeditor.fields import RichTextField
from django.db import models
from ckeditor.fields import RichTextField  # If using CKEditor

import re
from django.db import models
from django.utils.text import slugify
from ckeditor.fields import RichTextField

import re
from django.db import models
from django.utils.text import slugify

class Blogs(models.Model):
    blog_name = models.CharField(max_length=500)
    blog_images = models.ImageField(upload_to='blogs_images/', blank=True, null=True)
    blog_date = models.DateField()
    blog_description = RichTextField()
    blog_user_name = models.CharField(max_length=200, default='solarrse')
    blog_comments_count = models.IntegerField(default=0)
    blog_like_count = models.IntegerField(default=0)

    # SEO Fields
    seo_title = models.CharField(max_length=100, blank=True, null=True)
    seo_description = RichTextField(blank=True, null=True)
    seo_keywords = models.CharField(max_length=500, blank=True, null=True)
    blog_slug = models.SlugField(unique=True, max_length=200, blank=True, null=True)
    excerpt = models.CharField(max_length=255, blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.blog_slug:  # Only generate if empty
            clean_name = re.sub(r'[^\w\s-]', '', self.blog_name)  # Remove special characters except spaces and hyphens
            new_slug = slugify(clean_name)

            # Ensure unique slug
            counter = 1
            original_slug = new_slug
            while Blogs.objects.filter(blog_slug=new_slug).exists():
                new_slug = f"{original_slug}-{counter}"
                counter += 1

            self.blog_slug = new_slug

        super(Blogs, self).save(*args, **kwargs)

    def __str__(self):
        return self.blog_name






class Comments(models.Model):
    blog = models.ForeignKey(Blogs, on_delete=models.CASCADE, related_name='comments')
    user_name = models.CharField(max_length=200)
    comment_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user_name} on {self.blog.blog_name}"
    
from django.db import models
from django.utils.timezone import now

class UserComments(models.Model):
    user_name = models.CharField(max_length=200)
    comment_text = models.TextField()
    date = models.DateTimeField(default=now)
    reviews = models.PositiveIntegerField()

    def __str__(self):
        return f"Comment by {self.user_name} on {self.date.strftime('%Y-%m-%d %H:%M:%S')}"
