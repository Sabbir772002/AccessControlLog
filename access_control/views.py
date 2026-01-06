from rest_framework import viewsets, filters
from rest_framework.response import Response
from rest_framework import status
from .models import AccessLog
from .serializers import AccessLogSerializer


class AccessLogViewSet(viewsets.ModelViewSet):
    queryset = AccessLog.objects.all()
    serializer_class = AccessLogSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['card_id']

    def get_queryset(self):
        queryset = AccessLog.objects.all()
        card_id = self.request.query_params.get('card_id', None)
        if card_id:
            queryset = queryset.filter(card_id=card_id)
        return queryset
