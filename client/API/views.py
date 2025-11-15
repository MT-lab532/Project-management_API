from client.models import Client
from Client.API.serializer import ClientSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_views
from rest_framework import status 
from django.shortcuts import get_list_or_404


@api_views(['GET'])
def create_Clientlist(requeest):
    User= Client.objects.all()
    serializer = ClientSerializer(User,many=True)
    data =serializer.data
    return Response(data, status.HTTP_200_OK)




@api_views(['POST'])
def create_clientlist(request):
    data = request.data
    serializer = ClientSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response({
            "message":"Client Successfully added"
        }, status.HTTP_201_CREATED)
    return Response(serializer.errors, Status.HTTP_422_UNPROCESSABLE_ENTRY)


@api_views(['PUT'])
def client_update(request,id):
    data = request.data
    client = get_object_or_404(Client, id=id)
    serializer = ClientSerializer(data=data, instance= client)
    if serializer.is_valid():
        serializer.save()
        return Response({
            "message":"Client Successfully updated"
        }, status.HTTP_200_OK)
    return Response(serializer.errors, status.HTTP_422_UNPROCESSABLE_ENTITY)

@api_views(['DELETE'])
def Client_delete (requeest, id):
    client = get_object_or_400(Client, id=id)
    Client.delete()
    return Response("Client Deleted Successfully", status.HTTP_204_NO_CONTENT)



    
