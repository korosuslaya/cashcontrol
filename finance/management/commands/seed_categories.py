from django.core.management.base import BaseCommand
from finance.models import Category


class Command(BaseCommand):
    help = 'Seeds default income and expense categories'
    
    def handle(self, *args, **options):
        expense_categories = [
            {'name': 'Groceries', 'icon_key': 'shopping-cart'},
            {'name': 'Rent', 'icon_key': 'home'},
            {'name': 'Transportation', 'icon_key': 'car'},
            {'name': 'Dining Out', 'icon_key': 'food'},
            {'name': 'Entertainment', 'icon_key': 'entertainment'},
            {'name': 'Healthcare', 'icon_key': 'health'},
            {'name': 'Education', 'icon_key': 'education'},
            {'name': 'Travel', 'icon_key': 'travel'},
            {'name': 'Utilities', 'icon_key': 'bills'},
            {'name': 'Other Expenses', 'icon_key': 'other'},
        ]
        
        income_categories = [
            {'name': 'Salary', 'icon_key': 'salary'},
            {'name': 'Investment', 'icon_key': 'investment'},
            {'name': 'Freelance', 'icon_key': 'freelance'},
            {'name': 'Bonus', 'icon_key': 'bonus'},
            {'name': 'Gift', 'icon_key': 'gift'},
            {'name': 'Other Income', 'icon_key': 'other'},
        ]
        
        created_count = 0
        
        for cat_data in expense_categories:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                type='expense',
                defaults={
                    'icon_key': cat_data['icon_key'],
                    'is_default': True,
                    'owner': None
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created expense category: {category.name}')
                )
        
        for cat_data in income_categories:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                type='income',
                defaults={
                    'icon_key': cat_data['icon_key'],
                    'is_default': True,
                    'owner': None
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created income category: {category.name}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'\nSuccessfully seeded {created_count} default categories!')
        )
