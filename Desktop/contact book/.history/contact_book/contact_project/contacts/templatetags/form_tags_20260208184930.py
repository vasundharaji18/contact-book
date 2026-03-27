from django import template

register = template.Library()

@register.filter(name='add_class')
def add_class(field, css):
    """
    Adds CSS class to Django form field safely
    """
    if hasattr(field, 'as_widget'):
        existing_classes = field.field.widget.attrs.get('class', '')
        classes = f"{existing_classes} {css}".strip()
        return field.as_widget(attrs={"class": classes})
    
    return field
