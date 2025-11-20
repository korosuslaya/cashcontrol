from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q, Sum
from django.utils import timezone
from datetime import datetime, timedelta
from collections import defaultdict, OrderedDict
from .models import Category, Transaction
from .serializers import CategorySerializer, TransactionSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    pagination_class = None
    
    def get_queryset(self):
        user = self.request.user
        queryset = Category.objects.filter(
            Q(owner=user) | Q(is_default=True)
        )
        
        category_type = self.request.query_params.get('type')
        if category_type:
            queryset = queryset.filter(type=category_type)
        
        return queryset
    
    def destroy(self, request, *args, **kwargs):
        category = self.get_object()
        if category.is_default:
            return Response(
                {"detail": "Cannot delete default categories."},
                status=status.HTTP_403_FORBIDDEN
            )
        if category.owner != request.user:
            return Response(
                {"detail": "You can only delete your own categories."},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().destroy(request, *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        category = self.get_object()
        if category.is_default:
            return Response(
                {"detail": "Cannot update default categories."},
                status=status.HTTP_403_FORBIDDEN
            )
        if category.owner != request.user:
            return Response(
                {"detail": "You can only update your own categories."},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().update(request, *args, **kwargs)
    
    @action(detail=False, methods=['get'])
    def icons(self, request):
        icons = [
            'shopping-cart', 'home', 'car', 'food', 'entertainment',
            'health', 'education', 'travel', 'gift', 'bills',
            'salary', 'investment', 'freelance', 'bonus', 'other'
        ]
        return Response({'icons': icons})


class TransactionViewSet(viewsets.ModelViewSet):
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        queryset = Transaction.objects.filter(owner=user)
        
        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')
        month = self.request.query_params.get('month')
        
        if month:
            try:
                date = datetime.strptime(month, '%Y-%m')
                start_date = timezone.make_aware(date.replace(day=1, hour=0, minute=0, second=0, microsecond=0))
                if date.month == 12:
                    end_date = timezone.make_aware(date.replace(year=date.year + 1, month=1, day=1, hour=0, minute=0, second=0, microsecond=0))
                else:
                    end_date = timezone.make_aware(date.replace(month=date.month + 1, day=1, hour=0, minute=0, second=0, microsecond=0))
                queryset = queryset.filter(
                    occurred_at__gte=start_date,
                    occurred_at__lt=end_date
                )
            except ValueError:
                pass
        else:
            if start_date:
                queryset = queryset.filter(occurred_at__gte=start_date)
            if end_date:
                queryset = queryset.filter(occurred_at__lte=end_date)
        
        return queryset.order_by('-occurred_at')
    
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        group_by_day = request.query_params.get('group_by_day')
        
        if group_by_day:
            grouped_data = OrderedDict()
            for transaction in queryset:
                date = transaction.occurred_at.date()
                if date not in grouped_data:
                    grouped_data[date] = {
                        'date': date,
                        'transactions': [],
                        'total_amount': 0
                    }
                grouped_data[date]['transactions'].append(transaction)
                grouped_data[date]['total_amount'] += transaction.amount
            
            result = []
            for date, data in grouped_data.items():
                result.append({
                    'date': data['date'],
                    'transactions': TransactionSerializer(data['transactions'], many=True).data,
                    'total_amount': str(data['total_amount'])
                })
            
            return Response(result)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_summary(request):
    user = request.user
    now = timezone.now()
    start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    
    transactions_this_month = Transaction.objects.filter(
        owner=user,
        occurred_at__gte=start_of_month
    )
    
    income_this_month = transactions_this_month.filter(type='income').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    expense_this_month = transactions_this_month.filter(type='expense').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    all_income = Transaction.objects.filter(owner=user, type='income').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    all_expense = Transaction.objects.filter(owner=user, type='expense').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    balance = all_income - all_expense
    
    recent_transactions = Transaction.objects.filter(owner=user).order_by('-occurred_at')[:10]
    
    return Response({
        'balance': str(balance),
        'income_this_month': str(income_this_month),
        'expense_this_month': str(expense_this_month),
        'recent_transactions': TransactionSerializer(recent_transactions, many=True).data
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def expenses_pie(request):
    user = request.user
    month = request.query_params.get('month')
    
    if not month:
        now = timezone.now()
        start_date = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        if now.month == 12:
            end_date = now.replace(year=now.year + 1, month=1, day=1, hour=0, minute=0, second=0, microsecond=0)
        else:
            end_date = now.replace(month=now.month + 1, day=1, hour=0, minute=0, second=0, microsecond=0)
    else:
        try:
            date = datetime.strptime(month, '%Y-%m')
            start_date = timezone.make_aware(date.replace(day=1, hour=0, minute=0, second=0, microsecond=0))
            if date.month == 12:
                end_date = timezone.make_aware(date.replace(year=date.year + 1, month=1, day=1, hour=0, minute=0, second=0, microsecond=0))
            else:
                end_date = timezone.make_aware(date.replace(month=date.month + 1, day=1, hour=0, minute=0, second=0, microsecond=0))
        except ValueError:
            return Response(
                {"detail": "Invalid month format. Use YYYY-MM."},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    expenses = Transaction.objects.filter(
        owner=user,
        type='expense',
        occurred_at__gte=start_date,
        occurred_at__lt=end_date
    ).select_related('category')
    
    category_totals = defaultdict(lambda: {'amount': 0, 'icon_key': None, 'name': 'Без категории'})
    
    for expense in expenses:
        if expense.category:
            key = expense.category.id
            category_totals[key]['amount'] += expense.amount
            category_totals[key]['name'] = expense.category.name
            category_totals[key]['icon_key'] = expense.category.icon_key
        else:
            category_totals[None]['amount'] += expense.amount
    
    result = []
    colors = ['#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0', '#9966FF', '#FF9F40', '#FF6384', '#C9CBCF']
    
    for idx, (cat_id, data) in enumerate(category_totals.items()):
        result.append({
            'category_id': cat_id,
            'category_name': data['name'],
            'icon_key': data['icon_key'],
            'amount': str(data['amount']),
            'color': colors[idx % len(colors)]
        })
    
    return Response(sorted(result, key=lambda x: float(x['amount']), reverse=True))
