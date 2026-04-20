"""
URL configuration for sendsms project. 

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path, include, re_path
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.views.static import serve



from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings

from django.urls import path, include

from app import views
urlpatterns = [ 
    path('admin/', admin.site.urls),
    path('new_home_page', views.new_home_page, name='new_home_page'),
    path('base', views.base, name='base'),
    
    path('', views.send , name='send'),
    path('about_us', views.about_us, name='about_us'),
    path('careers', views.careers , name='careers'),
    path('faq', views.faq, name='faq'),
    path('hybrid_solor', views.hybrid_solor, name='hybrid_solor'),
    path('our_guarantee_page', views.our_guarantee_page, name='our_guarantee_page'),
    path('on_grid_system' , views.on_grid_system, name='on_grid_system'),
    path('service_one', views.service_one, name='service_one'),
    path('solar_monitoring_page', views.solar_monitoring_page, name='solar_monitoring_page'),
    path('why_rising_sun', views.why_rising_sun, name='why_rising_sun'),
    path('demo',views.demo, name='demo'),  
    path('review_page', views.review_page, name='review_page'),
    path('fetch-all-reviews/', views.fetch_all_reviews, name='fetch_all_reviews'),
    path('submit_review/', views.submit_review, name='submit_review'),
    path('careers_page', views.careers_page, name='careers_page'),
    path('certified_installer_page', views.certified_installer_page, name='certified_installer_page'),
    path('blogs/', views.blogs_page, name='blogs'),
    path('blogs/<slug:blog_slug>/', views.blog_detail, name='blog_detail'),

    path('add-comment/', views.add_comment, name='add_comment'),
    path('contact' , views.contact, name='contact'),
    path('ev_charging', views.ev_charging , name='ev_charging'),
    path('projects', views.projects, name='projects'),
    path('learning_center', views.learning_center, name='learning_center'),
    path('project_detail', views.project_detail, name='project_detail'),

    path('Industrial_service', views.Industrial_service, name='Industrial_service'),
    path('Commercial_Solar_Solutions', views.Commercial_Solar_Solutions, name='Commercial_Solar_Solutions'),
    path('Residential_Solar_Solutions', views.Residential_Solar_Solutions, name='Residential_Solar_Solutions'),
    
    path('rse_landing_page', views.rse_landing_page, name='rse_landing_page'),

    path('demo', views.demo, name='demo'),
    path('ckeditor/', include('ckeditor_uploader.urls')),
    
    


    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
    re_path(r'^static/(?P<path>.*)$', serve, {'document_root': settings.STATIC_ROOT}), 
    
    
    

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


