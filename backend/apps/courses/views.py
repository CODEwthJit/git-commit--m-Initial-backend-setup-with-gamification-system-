from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status,permissions
from .models import Course
from .serializers import CourseSerializer
from apps.users.models import UserProfile

class CourseListView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self,request):
        courses = Course.objects.all()
        serializer = CourseSerializer(courses,many=True)
        return Response(serializer.data)
    
class CourseCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self,request):
        try:
            profile = UserProfile.objects.get(user=request.user)
        except UserProfile.DoesNotExist:
            return Response(
                {"error": "User Profile not found"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if profile.role != 'teacher':
            return Response(
                {"error": "Only teachers can create courses"},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
