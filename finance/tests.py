from django.test import TestCase
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from decimal import Decimal
from datetime import datetime, timedelta
from .models import Category, Transaction
from .serializers import CategorySerializer, TransactionSerializer


class CategoryModelTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
    
    def test_create_default_category(self):
        category = Category.objects.create(
            name='Test Default',
            type='income',
            icon_key='test-icon',
            is_default=True,
            owner=None
        )
        self.assertTrue(category.is_default)
        self.assertIsNone(category.owner)
    
    def test_create_custom_category(self):
        category = Category.objects.create(
            name='Test Custom',
            type='expense',
            icon_key='test-icon',
            is_default=False,
            owner=self.user
        )
        self.assertFalse(category.is_default)
        self.assertEqual(category.owner, self.user)
    
    def test_default_category_cannot_have_owner(self):
        category = Category(
            name='Test',
            type='income',
            icon_key='test-icon',
            is_default=True,
            owner=self.user
        )
        with self.assertRaises(ValidationError):
            category.clean()
    
    def test_custom_category_must_have_owner(self):
        category = Category(
            name='Test',
            type='income',
            icon_key='test-icon',
            is_default=False,
            owner=None
        )
        with self.assertRaises(ValidationError):
            category.clean()


class TransactionModelTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.income_category = Category.objects.create(
            name='Salary',
            type='income',
            icon_key='salary',
            is_default=True
        )
        self.expense_category = Category.objects.create(
            name='Groceries',
            type='expense',
            icon_key='shopping-cart',
            is_default=True
        )
    
    def test_create_transaction_with_valid_data(self):
        transaction = Transaction.objects.create(
            owner=self.user,
            category=self.income_category,
            amount=Decimal('1000.00'),
            type='income',
            description='Monthly salary'
        )
        self.assertEqual(transaction.owner, self.user)
        self.assertEqual(transaction.amount, Decimal('1000.00'))
    
    def test_transaction_amount_must_be_positive(self):
        transaction = Transaction(
            owner=self.user,
            category=self.income_category,
            amount=Decimal('-100.00'),
            type='income'
        )
        with self.assertRaises(ValidationError):
            transaction.clean()
    
    def test_transaction_type_must_match_category_type(self):
        transaction = Transaction(
            owner=self.user,
            category=self.income_category,
            amount=Decimal('100.00'),
            type='expense'
        )
        with self.assertRaises(ValidationError):
            transaction.clean()
    
    def test_transaction_without_category(self):
        transaction = Transaction.objects.create(
            owner=self.user,
            category=None,
            amount=Decimal('50.00'),
            type='expense',
            description='No category transaction'
        )
        self.assertIsNone(transaction.category)


class CategoryViewSetTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        
        self.default_category = Category.objects.create(
            name='Default Income',
            type='income',
            icon_key='salary',
            is_default=True
        )
        
        self.custom_category = Category.objects.create(
            name='Custom Expense',
            type='expense',
            icon_key='custom',
            is_default=False,
            owner=self.user
        )
    
    def test_list_categories(self):
        response = self.client.get('/api/categories/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 2)
    
    def test_filter_categories_by_type(self):
        response = self.client.get('/api/categories/?type=income')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        for category in response.data:
            self.assertEqual(category['type'], 'income')
    
    def test_create_custom_category(self):
        data = {
            'name': 'New Custom',
            'type': 'expense',
            'icon_key': 'new-icon'
        }
        response = self.client.post('/api/categories/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['name'], 'New Custom')
        self.assertEqual(response.data['owner'], self.user.id)
        self.assertFalse(response.data['is_default'])
    
    def test_cannot_update_default_category(self):
        data = {'name': 'Updated Name'}
        response = self.client.patch(f'/api/categories/{self.default_category.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_cannot_delete_default_category(self):
        response = self.client.delete(f'/api/categories/{self.default_category.id}/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_can_update_custom_category(self):
        data = {'name': 'Updated Custom'}
        response = self.client.patch(f'/api/categories/{self.custom_category.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Updated Custom')
    
    def test_can_delete_custom_category(self):
        response = self.client.delete(f'/api/categories/{self.custom_category.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
    
    def test_get_icons_list(self):
        response = self.client.get('/api/categories/icons/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('icons', response.data)
        self.assertIsInstance(response.data['icons'], list)


class TransactionViewSetTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        
        self.category = Category.objects.create(
            name='Test Category',
            type='expense',
            icon_key='test',
            is_default=True
        )
        
        self.transaction = Transaction.objects.create(
            owner=self.user,
            category=self.category,
            amount=Decimal('100.00'),
            type='expense',
            description='Test transaction'
        )
    
    def test_list_transactions(self):
        response = self.client.get('/api/transactions/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)
    
    def test_create_transaction(self):
        data = {
            'category': self.category.id,
            'amount': '250.50',
            'type': 'expense',
            'description': 'New transaction'
        }
        response = self.client.post('/api/transactions/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['amount'], '250.50')
        self.assertEqual(response.data['owner'], self.user.id)
    
    def test_create_transaction_with_invalid_amount(self):
        data = {
            'category': self.category.id,
            'amount': '-50.00',
            'type': 'expense',
            'description': 'Invalid transaction'
        }
        response = self.client.post('/api/transactions/', data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_create_transaction_with_mismatched_type(self):
        data = {
            'category': self.category.id,
            'amount': '100.00',
            'type': 'income',
            'description': 'Mismatched transaction'
        }
        response = self.client.post('/api/transactions/', data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_filter_transactions_by_month(self):
        now = timezone.now()
        month_str = now.strftime('%Y-%m')
        response = self.client.get(f'/api/transactions/?month={month_str}')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_group_transactions_by_day(self):
        response = self.client.get('/api/transactions/?group_by_day=true')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        if len(response.data) > 0:
            self.assertIn('date', response.data[0])
            self.assertIn('transactions', response.data[0])
            self.assertIn('total_amount', response.data[0])


class DashboardEndpointsTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        
        self.income_category = Category.objects.create(
            name='Salary',
            type='income',
            icon_key='salary',
            is_default=True
        )
        
        self.expense_category = Category.objects.create(
            name='Groceries',
            type='expense',
            icon_key='shopping-cart',
            is_default=True
        )
        
        now = timezone.now()
        Transaction.objects.create(
            owner=self.user,
            category=self.income_category,
            amount=Decimal('5000.00'),
            type='income',
            description='Monthly salary',
            occurred_at=now
        )
        
        Transaction.objects.create(
            owner=self.user,
            category=self.expense_category,
            amount=Decimal('200.00'),
            type='expense',
            description='Groceries',
            occurred_at=now
        )
        
        Transaction.objects.create(
            owner=self.user,
            category=self.expense_category,
            amount=Decimal('150.00'),
            type='expense',
            description='More groceries',
            occurred_at=now
        )
    
    def test_dashboard_summary(self):
        response = self.client.get('/api/dashboard/summary/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        self.assertIn('balance', response.data)
        self.assertIn('income_this_month', response.data)
        self.assertIn('expense_this_month', response.data)
        self.assertIn('recent_transactions', response.data)
        
        balance = Decimal(response.data['balance'])
        income = Decimal(response.data['income_this_month'])
        expense = Decimal(response.data['expense_this_month'])
        
        self.assertEqual(income, Decimal('5000.00'))
        self.assertEqual(expense, Decimal('350.00'))
        self.assertEqual(balance, income - expense)
    
    def test_expenses_pie_chart(self):
        response = self.client.get('/api/dashboard/expenses-pie/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        self.assertIsInstance(response.data, list)
        if len(response.data) > 0:
            self.assertIn('category_name', response.data[0])
            self.assertIn('amount', response.data[0])
            self.assertIn('color', response.data[0])
            self.assertIn('icon_key', response.data[0])
            
            total_expenses = sum(Decimal(item['amount']) for item in response.data)
            self.assertEqual(total_expenses, Decimal('350.00'))
    
    def test_expenses_pie_chart_with_month(self):
        now = timezone.now()
        month_str = now.strftime('%Y-%m')
        response = self.client.get(f'/api/dashboard/expenses-pie/?month={month_str}')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsInstance(response.data, list)


class AuthenticationTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
    
    def test_endpoints_require_authentication(self):
        client = APIClient()
        
        endpoints = [
            '/api/categories/',
            '/api/transactions/',
            '/api/dashboard/summary/',
            '/api/dashboard/expenses-pie/',
        ]
        
        for endpoint in endpoints:
            response = client.get(endpoint)
            self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_jwt_token_authentication(self):
        response = self.client.post('/api/token/', {
            'username': 'testuser',
            'password': 'testpass'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
        
        access_token = response.data['access']
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {access_token}')
        
        response = client.get('/api/categories/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
