from rest_framework import serializers
from .models import User




class UserSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})
    confirm_password = serializers.CharField(write_only=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'username', 'email', 'password', "confirm_password"]

    def create(self, validated_data):
        password = validated_data.pop('password')
        confirm_password = validated_data.pop('confirm_password')

        user = User.objects.create(**validated_data)
        print("user", user)
        user.set_password(password)
        user.save()
        return user


    def validate(self, data):
        if data["password"] != data["confirm_password"]:
            raise serializers.ValidationError("password and confirm password does not match")
        return data


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})



class UserRoleUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', "username", "role"]
        read_only_fields = ["id", "username"]

    def validate(self, data):
        request = self.context.get("request")
        new_role = data.get("role")
        if request and self.instance == request.user and new_role != "super-admin":
            raise serializers.ValidationError({"role": "You cannot downgrade your own super-admin role."})
        return data

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "first_name", "last_name", "username", "email", "role"]
        read_only_fields = ["id", "username", "role"]