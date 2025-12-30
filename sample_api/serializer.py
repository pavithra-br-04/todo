from rest_framework import serializers
from sample_api.models import SampleModel,User

class Sampleserializer(serializers.ModelSerializer):
    
    class Meta:
        
        model = SampleModel
        
        fields = "__all__"  
    

