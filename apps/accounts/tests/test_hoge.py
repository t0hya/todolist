import factory
from apps.accounts import models as Model
from django.test import TestCase
from django.contrib.auth import get_user_model
from .factories import UserFactory

User = get_user_model()


class JohnFactory(factory.Factory):
    class Meta:
        model = Model.User

    username = "John"
    email = "john@mail.com"
    password = "SecretPassword"


class TestHoge(TestCase):

    def test_fugafuga(self):
        john = JohnFactory()

        hoge = UserFactory(username="hoge")

        print(john.username)
        print(john.email)
        print(john.password)
