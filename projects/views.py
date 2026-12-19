from django.db.models import Count, Q, Sum
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from accounts.permissions import IsOwner
from invoices.models import Invoice
from projects.models import Project
from projects.serializers import ProjectSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsOwner]
    filterset_fields = ["status", "client"]
    search_fields = ["name", "description", "client__name"]

    def get_queryset(self):
        qs = (
            Project.objects.filter(owner=self.request.user)
            .select_related("client", "owner")
            .annotate(
                invoice_count=Count("invoices", distinct=True),
                billed=Sum("invoices__total", filter=Q(invoices__status="paid")),
            )
        )
        search = self.request.query_params.get("search")
        if search:
            qs = qs.filter(
                Q(name__icontains=search)
                | Q(description__icontains=search)
                | Q(client__name__icontains=search)
            )
        return qs

    @action(detail=True, methods=["get"])
    def invoices(self, request, pk=None):
        project = self.get_object()
        invoices = Invoice.objects.filter(project=project, owner=request.user)
        serializer = __import__("invoices.serializers", fromlist=["InvoiceSerializer"]).InvoiceSerializer(
            invoices, many=True, context={"request": request}
        )
        return Response(serializer.data)
