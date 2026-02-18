from django.contrib.auth.models import Group

def create_roles():
    roles = ['admin', 'reception', 'kitchen', 'manager']
    for role in roles:
        Group.objects.get_or_create(name=role)
