from django.contrib import admin
from django.urls import path, include      # 1. Added include here
from django.conf import settings           # 2. Added settings import
from django.conf.urls.static import static # 2. Added static import

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),       # 3. Added app routing
    path('jobs/', include('jobs.urls')),       # 3. Added app routing
    path('analyzer/', include('analyzer.urls')), # 3. Added app routing
]

# 4. Added development server media support
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
