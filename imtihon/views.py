from rest_framework import generics
from .models import Notebook
from .serializers import NotebookApiSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class NotebookListView(generics.ListAPIView):
    queryset = Notebook.objects.all()
    serializer_class = NotebookApiSerializer

class NotebookDeleteView(generics.DestroyAPIView):
    queryset = Notebook.objects.all()
    serializer_class = NotebookApiSerializer


class NotebookCreateView(APIView):
    def post(self, request):
        serializer = NotebookApiSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class NotebookDetailView(APIView):
    def get(self, request, pk):
        try:
            notebook = Notebook.objects.get(pk=pk)
        except:
            return Response({"status": "serializerda hatolik"}, status=status.HTTP_404_NOT_FOUND)
        serializer = NotebookApiSerializer(notebook)
        return Response(serializer.data)


class NotebookUpdateView(APIView):
    def put(self, request, pk):
        try:
            notebook = Notebook.objects.get(pk=pk)
        except:
            return Response({"status": "hatolik"}, status=status.HTTP_404_NOT_FOUND)
        serializer = NotebookApiSerializer(notebook, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        try:
            notebook = Notebook.objects.get(pk=pk)
        except:
            return Response({"status": "hatolik"}, status=status.HTTP_404_NOT_FOUND)
        serializer = NotebookApiSerializer(notebook, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class NotebookMixedView(APIView):
    def get(self, request, pk):
        try:
            notebook = Notebook.objects.get(pk=pk)
        except:
            return Response({"status": "serializerda hatolik"}, status=status.HTTP_404_NOT_FOUND)
        serializer = NotebookApiSerializer(notebook)
        return Response(serializer.data)
    def put(self, request, pk):
        try:
            notebook = Notebook.objects.get(pk=pk)
        except:
            return Response({"status": "hatolik"}, status=status.HTTP_404_NOT_FOUND)
        serializer = NotebookApiSerializer(notebook, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        try:
            notebook = Notebook.objects.get(pk=pk)
        except:
            return Response({"status": "hatolik"}, status=status.HTTP_404_NOT_FOUND)
        serializer = NotebookApiSerializer(notebook, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
