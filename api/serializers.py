from rest_framework import serializers
from django.contrib.auth.models import User
from blog.models import Post, Comment


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name']
        read_only_fields = ['id']


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']
        read_only_fields = ['id']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
        )
        return user


class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'post', 'author', 'body', 'is_approved', 'created_at', 'updated_at']
        read_only_fields = ['id', 'post', 'author', 'is_approved', 'created_at', 'updated_at']

    def validate_body(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Текст комментария не может быть пустым.")
        return value


class CommentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['body']

    def validate_body(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Текст комментария не может быть пустым.")
        return value


class PostListSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ['id', 'author', 'title', 'is_published', 'created_at', 'updated_at', 'comments_count']
        read_only_fields = ['id', 'author', 'created_at', 'updated_at']

    def get_comments_count(self, obj):
        return obj.comments.filter(is_approved=True).count()


class PostDetailSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    comments = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ['id', 'author', 'title', 'body', 'is_published', 'created_at', 'updated_at', 'comments', 'comments_count']
        read_only_fields = ['id', 'author', 'created_at', 'updated_at']

    def get_comments(self, obj):
        approved = obj.comments.filter(is_approved=True).select_related('author')
        return CommentSerializer(approved, many=True).data

    def get_comments_count(self, obj):
        return obj.comments.filter(is_approved=True).count()


class PostCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'title', 'body', 'is_published']
        read_only_fields = ['id']

    def validate_title(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Название не может быть пустым.")
        return value

    def validate_body(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Текст поста не может быть пустым.")
        return value
