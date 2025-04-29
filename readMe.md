how to create venv in macos

```bash
python3 -m venv venv
```

how to activate venv in macos

```bash
source venv/bin/activate
```

how to install django in venv

```bash
pip install django
```

how to install django rest framework in venv

```bash
pip install djangorestframework
```

how to create django project

```bash
django-admin startproject mysite
```

how to run django project

```bash
python manage.py runserver
```



how to create django app

```bash
python manage.py startapp myapp
```

how to register app in django project

restframework

```bash
INSTALLED_APPS = [
    'rest_framework',
    'myapp',
]
```

how to create django model

```bash
from django.db import models

# Create your models here.


class Person(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()

    def __str__(self):
        return self.name

# one to one relation
class PersonDetail(models.Model):
    person = models.OneToOneField(Person, on_delete=models.CASCADE)
    address = models.CharField(max_length=200)

    def __str__(self):
        return self.person.name

# one to many relation
class Car(models.Model):
    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    price = models.IntegerField()

    def __str__(self):
        return self.person.name
``` 

how to create serializer create serializer file name serializer.py

```bash
from rest_framework import serializers
from .models import Car, Person, PersonDetail



class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields = '__all__'

class PersonDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = PersonDetail
        fields = '__all__'


class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = '__all__'



```
now create view in views.py file

```bash
from rest_framework import viewsets
from .models import Car, Person, PersonDetail
from .serializer import CarSerializer, PersonSerializer, PersonDetailSerializer

class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer

class PersonViewSet(viewsets.ModelViewSet):
    queryset = Person.objects.all()
    serializer_class = PersonSerializer

class PersonDetailViewSet(viewsets.ModelViewSet):
    queryset = PersonDetail.objects.all()
    serializer_class = PersonDetailSerializer


class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer


```

now create urls.py file

```bash
from django.urls import path, include
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'cars', CarViewSet)
router.register(r'persons', PersonViewSet)
router.register(r'person-details', PersonDetailViewSet) 


urlpatterns = [
    path('', include(router.urls)),
]

```

now create urls.py file in mysite directory

```bash
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('myapp.urls')),
]

```



# now i want to create the car 
{
    "name": "BMW",
    "price": 100000,
    "person": 1
}

# now i want to create the person
{
    "name": "John",
    "age": 20
}

# now i want to create the person detail
{
    "person": 1,
    "address": "123 Main St"
}

# now i want to create the car
{
    "person": 1,
    "name": "BMW",
    "price": 100000
}