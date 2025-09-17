"""
URL configuration for MyProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.contrib import admin
from django.urls import path
from MyProject import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),
    # path('show-me/', views.showMe),
    # path('contact/', views.contact),
    # path('contact-details/<courseid>', views.contactDetail)
    path('about.html', views.about),
    path('class-i.html', views.class_i),
    path('contact.html', views.contact),
    path('stu_profile.html', views.profile),
]
