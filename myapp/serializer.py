from rest_framework import serializers
from .models import Car, Person, PersonDetail


# CarSerializer is a ModelSerializer class that converts Car model instances into JSON format
# and vice versa. This is essential for RESTful API operations.
#
# Why:
# - Serializers transform complex data types (like Django models) into Python native datatypes
#   that can then be easily rendered into JSON, XML, or other content types.
# - They also provide deserialization, allowing parsed data to be converted back into complex types.
#
# What:
# - This serializer is specifically for the Car model, which has a ForeignKey relationship to Person.
# - It includes all fields from the Car model (name, price, and person foreign key).
#
# How it works:
# - The ModelSerializer class automatically generates fields based on the model.
# - The Meta class defines configuration options:
#   - 'model = Car' specifies which model to serialize
#   - 'fields = "__all__"' includes all model fields in the serialization
# - When serializing, it converts model instances to dictionaries
# - When deserializing, it validates incoming data and converts it to model instances
class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = '__all__'


# PersonSerializer is a ModelSerializer class that converts Person model instances into JSON format
# and vice versa. This is essential for RESTful API operations.
#
# Why:
# - Serializers transform complex data types (like Django models) into Python native datatypes
#   that can then be easily rendered into JSON, XML, or other content types.
# - They also provide deserialization, allowing parsed data to be converted back into complex types.
#
# What:
# - This serializer is specifically for the Person model, which has a one-to-one relationship with PersonDetail.
# - It includes all fields from the Person model (name, age).
#
# How it works:
# - The ModelSerializer class automatically generates fields based on the model.
# - The Meta class defines configuration options:
#   - 'model = Person' specifies which model to serialize
#   - 'fields = "__all__"' includes all model fields in the serialization
# - When serializing, it converts model instances to dictionaries
# - When deserializing, it validates incoming data and converts it to model instances

class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields = '__all__'


# PersonDetailSerializer is a ModelSerializer class that converts PersonDetail model instances into JSON format
# and vice versa. This is essential for RESTful API operations.
#
# Why:
# - Serializers transform complex data types (like Django models) into Python native datatypes
#   that can then be easily rendered into JSON, XML, or other content types.
# - They also provide deserialization, allowing parsed data to be converted back into complex types.
#
# What:
# - This serializer is specifically for the PersonDetail model, which has a one-to-one relationship with Person.
# - It includes all fields from the PersonDetail model (person foreign key, address).
#
# How it works:
# - The ModelSerializer class automatically generates fields based on the model.
# - The Meta class defines configuration options:
#   - 'model = PersonDetail' specifies which model to serialize
#   - 'fields = "__all__"' includes all model fields in the serialization
# - When serializing, it converts model instances to dictionaries
# - When deserializing, it validates incoming data and converts it to model instances
class PersonDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = PersonDetail
        fields = '__all__'


# CarSerializer is a ModelSerializer class that converts Car model instances into JSON format
# and vice versa. This is essential for RESTful API operations.
#
# Why:
# - Serializers transform complex data types (like Django models) into Python native datatypes
#   that can then be easily rendered into JSON, XML, or other content types.
# - They also provide deserialization, allowing parsed data to be converted back into complex types.
#
# What:
# - This serializer is specifically for the Car model, which has a ForeignKey relationship to Person.
# - It includes all fields from the Car model (name, price, and person foreign key).
#
# How it works:
# - The ModelSerializer class automatically generates fields based on the model.
# - The Meta class defines configuration options:
#   - 'model = Car' specifies which model to serialize
#   - 'fields = "__all__"' includes all model fields in the serialization
# - When serializing, it converts model instances to dictionaries
# - When deserializing, it validates incoming data and converts it to model instances

class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = '__all__'
