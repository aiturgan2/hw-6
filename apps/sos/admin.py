from django.contrib import admin
from apps.sos.models import CompanyInfo
from apps.sos.models import MyInfo

# Register your models here.
admin.site.register(MyInfo)
admin.site.register(CompanyInfo)