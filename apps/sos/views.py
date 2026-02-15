from django.shortcuts import render
from apps.sos.models import CompanyInfo
from apps.sos.models import MyInfo
#from templates import base, homepage, sierra, urmat

# Create your views here.
def base_view(request):
    myinfo = MyInfo.objects.first()
    return render(request, 'base.html', locals())

def homepage_view(request):
    return render(request, 'homepage.html', locals())

def sierra_view(request):
    companyinfo = CompanyInfo.objects.first()
    return render(request, 'sierra.html', locals())

def urmat_view(request):
    companyinfo = CompanyInfo.objects.first()
    return render(request, 'urmat.html', locals())
