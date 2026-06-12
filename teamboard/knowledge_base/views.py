from django.db.models import Count
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import APIKey, Query
from .permissions import IsAdminCompany
from .serializers import APIKeySerializer, KBSummarySerializer


class KBQueryView(APIView):
    """
    POST /api/auth/kb/query/
    Requires: JWT Bearer token (any authenticated company).

    Body: { "search": "<term>" }

    - Extracts `company` from request.user.company — never from the request body.
    - Searches APIKey.question and APIKey.answer using __icontains (case-insensitive).
    - Returns top 5 matching results.
    - Logs every query to the Query model regardless of result count.
    - Returns 400 if `search` field is missing or blank.
    - Returns 404 if no company profile found for this user.
    """

    def post(self, request):
        search_term = request.data.get('search', '').strip()
        if not search_term:
            return Response(
                {"error": "The `search` field is required and cannot be blank."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            company = request.user.company
        except Exception:
            return Response(
                {"error": "No company profile found for this user."},
                status=status.HTTP_404_NOT_FOUND,
            )

        # Search both question and answer fields using Django ORM __icontains
        results = APIKey.objects.filter(
            question__icontains=search_term
        ) | APIKey.objects.filter(
            answer__icontains=search_term
        )
        results = results.distinct()[:5]

        result_count = results.count()

        # Log the query regardless of result count
        Query.objects.create(
            company=company,
            question=search_term,
            search_term=search_term,
            result_count=result_count,
        )

        serialized = APIKeySerializer(results, many=True)
        return Response(
            {
                "search": search_term,
                "result_count": result_count,
                "results": serialized.data,
            },
            status=status.HTTP_200_OK,
        )


class KBSummaryView(APIView):
    """
    GET /api/admin/kb-summary/
    Requires: JWT Bearer token with Admin role (IsAdminCompany permission).

    Returns platform-wide usage statistics:
    - total_queries: count of all Query records
    - unique_companies: distinct company count from Query
    - top_5_search_terms: top 5 search_term values by frequency, grouped and sorted desc
    """
    permission_classes = [IsAdminCompany]

    def get(self, request):
        total_queries = Query.objects.count()

        unique_companies = (
            Query.objects.values('company').distinct().count()
        )

        top_5_search_terms = (
            Query.objects.values('search_term')
            .annotate(count=Count('search_term'))
            .order_by('-count')[:5]
        )

        return Response(
            {
                "total_queries": total_queries,
                "unique_companies": unique_companies,
                "top_5_search_terms": list(top_5_search_terms),
            },
            status=status.HTTP_200_OK,
        )
