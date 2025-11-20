from rest_framework import serializers
from django.core.exceptions import ValidationError as DjangoValidationError
from .models import Category, Transaction


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'type', 'icon_key', 'is_default', 'owner', 'created_at', 'updated_at']
        read_only_fields = ['id', 'is_default', 'created_at', 'updated_at']
    
    def validate(self, data):
        instance = self.instance
        if instance and instance.is_default:
            raise serializers.ValidationError("Cannot modify default categories.")
        
        if 'owner' not in data and not instance:
            data['owner'] = self.context['request'].user
        
        try:
            if instance:
                test_category = Category(
                    id=instance.id,
                    name=data.get('name', instance.name),
                    type=data.get('type', instance.type),
                    icon_key=data.get('icon_key', instance.icon_key),
                    is_default=instance.is_default,
                    owner=data.get('owner', instance.owner)
                )
            else:
                test_category = Category(**data)
            test_category.clean()
        except DjangoValidationError as e:
            raise serializers.ValidationError(e.messages)
        
        return data
    
    def create(self, validated_data):
        if 'owner' not in validated_data:
            validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)


class TransactionSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_icon = serializers.CharField(source='category.icon_key', read_only=True)
    
    class Meta:
        model = Transaction
        fields = [
            'id', 'owner', 'category', 'category_name', 'category_icon',
            'amount', 'type', 'description', 'occurred_at',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'owner', 'created_at', 'updated_at']
    
    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than 0.")
        return value
    
    def validate(self, data):
        category = data.get('category')
        transaction_type = data.get('type')
        
        if category and transaction_type and category.type != transaction_type:
            raise serializers.ValidationError({
                'category': f"Category type '{category.type}' must match transaction type '{transaction_type}'."
            })
        
        owner = self.context['request'].user
        if category and category.owner and category.owner != owner:
            raise serializers.ValidationError({
                'category': "You can only use your own custom categories or shared default categories."
            })
        
        return data
    
    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)


class TransactionGroupedSerializer(serializers.Serializer):
    date = serializers.DateField()
    transactions = TransactionSerializer(many=True, read_only=True)
    total_amount = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
