from django.shortcuts import render

# Create your views here.
# from client.models import Client
# from client.api.serializer import ClientSerializer
# from rest_framework.response import Response
# from rest_framework.decorators import api_view
# from rest_framework import status

# @api_view(['GET'])
# def clientlist(request):
#     user = Client.objects.all()
#     serializer = ClientSerializer(user, many=True)
#     data = serializer.data
#     return Response(data, status.HTTP_200_OK)



# @api_view(['POST'])
# def create_client(request):
#     data = request.data
#     serializer = ClientSerializer(data=data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response({
#             "message":"Client Successfully added"
#         }, status.HTTP_201_CREATED)
#     return Response(serializer.errors, status.HTTP_422_UNPROCESSABLE_ENTITY)
