from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('base/', TemplateView.as_view(template_name='base.html')),
    path('questions/', include('main.urls')),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
