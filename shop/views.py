from rest_framework import viewsets
from .models import Customer
from .serializers import CustomerSerializer
from django.http import HttpResponse

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer



def home(request):
    return HttpResponse("<h1>Welcome to the Customer Orders API</h1>")

