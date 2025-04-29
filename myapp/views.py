from django.shortcuts import render


# Create your views here.
from rest_framework import viewsets
from .models import Car, Person, PersonDetail
from .serializer import CarSerializer, PersonSerializer, PersonDetailSerializer


# CarViewSet is a ModelViewSet class that provides CRUD operations for the Car model.
# 
# Why:
# - ModelViewSet combines the functionality of multiple viewsets, providing a complete set of
#   actions for RESTful APIs (list, create, retrieve, update, partial_update, destroy).
# - It eliminates the need to write repetitive code for standard database operations.
# - It follows Django REST framework's convention for clean, maintainable API endpoints.
#
# What:
# - This viewset handles all HTTP methods (GET, POST, PUT, PATCH, DELETE) for Car objects.
# - It automatically maps URLs to appropriate actions based on HTTP method and URL pattern.
# - It uses CarSerializer to convert between Car model instances and JSON representations.
#
# How it works:
# - The 'queryset' attribute defines which objects are available for the view.
#   Here, we're using all Car objects from the database.
# - The 'serializer_class' attribute specifies which serializer to use for data conversion.
# - When a request comes in, the viewset:
#   1. Selects the appropriate action based on the HTTP method
#   2. Retrieves the requested data using the queryset
#   3. Serializes/deserializes data using the specified serializer
#   4. Returns an appropriate response with proper status codes
class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer

# PersonViewSet is a ModelViewSet class that provides CRUD operations for the Person model.
# 
# Why:
# - Similar to CarViewSet, it provides a complete set of actions for RESTful APIs.
# - It eliminates the need to write repetitive code for standard database operations.
# - It follows Django REST framework's convention for clean, maintainable API endpoints.
#
# What:
# - This viewset handles all HTTP methods (GET, POST, PUT, PATCH, DELETE) for Person objects.
# - It automatically maps URLs to appropriate actions based on HTTP method and URL pattern.
# - It uses PersonSerializer to convert between Person model instances and JSON representations.
#
# How it works:
# - Similar to CarViewSet, it follows the same pattern for handling HTTP requests and responses.
# - The 'queryset' attribute defines which objects are available for the view.
#   Here, we're using all Person objects from the database.
# - The 'serializer_class' attribute specifies which serializer to use for data conversion.
# - When a request comes in, the viewset:
#   1. Selects the appropriate action based on the HTTP method
#   2. Retrieves the requested data using the queryset
#   3. Serializes/deserializes data using the specified serializer
#   4. Returns an appropriate response with proper status codes






class PersonViewSet(viewsets.ModelViewSet):
    queryset = Person.objects.all()
    serializer_class = PersonSerializer

# PersonDetailViewSet is a ModelViewSet class that provides CRUD operations for the PersonDetail model.
# 
# Why:
# - Similar to PersonViewSet, it provides a complete set of actions for RESTful APIs.
# - It eliminates the need to write repetitive code for standard database operations.
# - It follows Django REST framework's convention for clean, maintainable API endpoints.
#
# What:
# - This viewset handles all HTTP methods (GET, POST, PUT, PATCH, DELETE) for PersonDetail objects.
# - It automatically maps URLs to appropriate actions based on HTTP method and URL pattern.
# - It uses PersonDetailSerializer to convert between PersonDetail model instances and JSON representations.
#
# How it works:
# - Similar to PersonViewSet, it follows the same pattern for handling HTTP requests and responses.
# - The 'queryset' attribute defines which objects are available for the view.
#   Here, we're using all PersonDetail objects from the database.
# - The 'serializer_class' attribute specifies which serializer to use for data conversion.
# - When a request comes in, the viewset:
#   1. Selects the appropriate action based on the HTTP method
#   2. Retrieves the requested data using the queryset
#   3. Serializes/deserializes data using the specified serializer
#   4. Returns an appropriate response with proper status codes




class PersonDetailViewSet(viewsets.ModelViewSet):
    queryset = PersonDetail.objects.all()
    serializer_class = PersonDetailSerializer



# CarViewSet is a ModelViewSet class that provides CRUD operations for the Car model.
# 
# Why:
# - Similar to PersonDetailViewSet, it provides a complete set of actions for RESTful APIs.
# - It eliminates the need to write repetitive code for standard database operations.
#
# What:
# - This viewset handles all HTTP methods (GET, POST, PUT, PATCH, DELETE) for Car objects.
# - It automatically maps URLs to appropriate actions based on HTTP method and URL pattern.
# - It uses CarSerializer to convert between Car model instances and JSON representations.
#
# How it works:
# - Similar to PersonDetailViewSet, it follows the same pattern for handling HTTP requests and responses.
# - The 'queryset' attribute defines which objects are available for the view.
#   Here, we're using all Car objects from the database.
# - The 'serializer_class' attribute specifies which serializer to use for data conversion.
# - When a request comes in, the viewset:
#   1. Selects the appropriate action based on the HTTP method
#   2. Retrieves the requested data using the queryset


class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
