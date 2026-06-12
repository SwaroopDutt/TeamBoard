from django.db import models
from auth_api.models import Company


class APIKey(models.Model):
    """
    Pre-populated knowledge base entries. Admins create/manage these.
    Companies do NOT create or modify these — they only query them.
    """
    question = models.TextField()
    answer = models.TextField()
    category = models.CharField(max_length=100, default='general')

    def __str__(self):
        return f"[{self.category}] {self.question[:60]}"


class Query(models.Model):
    """
    Logs every search a company makes against the knowledge base.
    Used for admin analytics (summary endpoint).
    """
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='queries')
    question = models.TextField()
    search_term = models.CharField(max_length=255)
    result_count = models.IntegerField(default=0)
    query_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-query_date']

    def __str__(self):
        return f"{self.company.company_name} | {self.search_term} | {self.query_date}"
