
from django.contrib.auth.models import member

from member.API.serializer import memberinfoSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

@api_view(['GET'])
def clientlist(request):
    user = member.objects.all()
    serializer = memberinfoSerializer(user, many=True)
    data = serializer.data
    return Response(data, status.HTTP_200_OK)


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