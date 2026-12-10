import secrets
from django.conf import settings
from django.core.management import execute_from_command_line
from django.http import HttpResponse
from django.urls import path
settings.configure(
 DEBUG=False,
 SECRET_KEY=secrets.token_urlsafe(32),
 ROOT_URLCONF=__name__,
 ALLOWED_HOSTS=["*"],
)
def home(request):
 return HttpResponse("secure-demo container is running\n")
urlpatterns = [path("", home)]
execute_from_command_line(["manage.py", "runserver", "0.0.0.0:8080"])
