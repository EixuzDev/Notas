from django.shortcuts import render
from django.db import transaction
from django.db.models import ProtectedError
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Nota
from .serializer import NotaSerializer

# Create your views here.
        

@api_view(['GET','POST','PUT'])
def note_detail(request,pk=None):
    
    if request.method == 'GET':
        notes = Nota.objects.all()
        serializer=NotaSerializer(notes, many=True)
        return Response(serializer.data)
    
    if request.method=='POST':
        try:
            with transaction.atomic():
                serializer = NotaSerializer(data = request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response({'Mensaje':'Creado Correctamente'}, status=status.HTTP_201_CREATED)
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'Error':'Error interno en el servidor', 'detalle':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    if request.method == 'PUT':
        try:
            notes = Nota.objects.get(pk=pk)
        except Nota.DoesNotExist:
            return Response({'Error':'No encontrado'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = NotaSerializer(notes, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'Mensaje':'Editado Correctamente'}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
        
