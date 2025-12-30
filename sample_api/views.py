from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from sample_api.serializer import Sampleserializer
from sample_api.models import SampleModel
from rest_framework import status

class SamplelistCreateView(APIView):
    
    def get(self,request):#used to list all the data from do to client as Response
        
        student_details = SampleModel.objects.all() # get all objects from the model
        
        serializer = Sampleserializer(student_details,many = True)
        
        return Response(serializer.data)
    
    def post(self,request):
        
        serializer = Sampleserializer(data = request.POST)
        
        if serializer.is_valid():
            
            serializer.save()
            
            return Response(status=status.HTTP_200_OK)

        return Response(status=status.HTTP_400_BAD_REQUEST)
    
class StudentupdateretrievedeleteView(APIView):

    def get(self,request,**kwargs):

     id = kwargs.get('pk') 

     student = get_object_or_404(SampleModel, id = id)

     serializer = Sampleserializer(student, many = False)

     return Response(serializer.data,status=status.HTTP_200_OK)
    

    def put(self,request,**kwargs):

     id = kwargs.get('pk') 

     student = get_object_or_404(SampleModel, id = id)

     serializer = Sampleserializer(student, data = request.data)

     if serializer.is_valid():

            serializer.save()

            return Response(serializer.data,status = status.HTTP_201_CREATED)
        
     return Response(serializer.data,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,**kwargs):

     id = kwargs.get('pk') 

     student = get_object_or_404(SampleModel, id = id)

     student.delete()

     return Response({"message":"object deleted successfully"}, status= status.HTTP_200_OK)