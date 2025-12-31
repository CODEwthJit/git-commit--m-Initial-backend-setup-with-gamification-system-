"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path,include
from django.http import JsonResponse

def home(request):
    return JsonResponse({"status": "Backend running successfully"})

urlpatterns = [
    path('',home),
    path('admin/', admin.site.urls),
    path('api/users/',include('apps.users.urls')),
    path('api/courses/',include('apps.courses.urls')),
    path('api/quizzes/', include('apps.quizzes.urls')),
    path('api/lessons/', include('apps.lessons.urls')),
    path("api/dashboard/", include("apps.progress.urls")),
]
