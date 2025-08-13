from django import template

register = template.Library()

@register.filter
def until(value, arg):
    return range(int(value), int(arg))

def sum(objects, attr):
    return sum(obj[attr] for obj in objects)

