from django.shortcuts import render,redirect
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from . models import Advocate, Company
from .serializers import AdvocateSerialiser,CompanySerialiser
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from django.db.models import Q

# Create your views here.
@api_view(['GET'])
def endpoints(request):
    data=['/advocates', 'advocates/:username']
    return Response(data)

@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def advocate_list(request):
    if request.method=='GET':
        
        query=request.GET.get('query')
        if query == None:
            query=''
        advocates=Advocate.objects.filter(Q(username__icontains=query) | Q(bio__icontains=query))
        serializer=AdvocateSerialiser(advocates,many=True)
        return Response(serializer.data)
    
    if request.method == "POST":
        advocate=Advocate.objects.create(username=request.data['username'],
                                         bio=request.data['bio'])
        serializer=AdvocateSerialiser(advocate, many=False)
        return Response(serializer.data)


@api_view(['GET','PUT','DELETE'])
def advocate_detail(request,username):
    advocates=Advocate.objects.get(username=username)
    if request.method=='GET':
        serializer=AdvocateSerialiser(advocates,many=False)
        return Response(serializer.data)
    
    if request.method=='PUT':
        advocates.username=request.data['username']
        advocates.bio=request.data['bio']
        advocates.save()
        serializer=AdvocateSerialiser(advocates,many=False)
        return Response(serializer.data)
    
    if request.method == 'DELETE':
        advocates.delete ()
        return redirect ('/advocates/')
    

@api_view(['GET'])
def companies_list(request):
    companies=Company.objects.all()
    serialiser=CompanySerialiser(companies,many=True)
    return Response(serialiser.data)

# @api_view(['POST'])
# def login(request):
#     username = request.data.get('username')
#     password = request.data.get('password')
#     user = authenticate(username=username, password=password)
#     if user is None:
#         return Response({"detail": "Invalid credentials"}, status=400)
#     refresh = RefreshToken.for_user(user)

#     return Response({
#         "refresh": str(refresh),
#         "access": str(refresh.access_token)
#     })




