import factory
from factory.django import DjangoModelFactory

from apps.accounts.tests.factories import UserFactory


class TodoFactory(DjangoModelFactory):
    class Meta:
        model = "todos.Todo"

    user = factory.SubFactory(UserFactory)
    title = factory.Sequence(lambda n: f"Todo {n}")
    description = ""
    is_done = False
