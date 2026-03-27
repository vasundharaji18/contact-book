from django.shortcuts import render, redirect, get_object_or_404
from .models import Contact
from .forms import ContactForm

from django.contrib.auth.decorators import login_required

def contact_list(request):

    query = request.GET.get('q')

    if query:
        contacts = Contact.objects.filter(name__icontains=query) | \
                   Contact.objects.filter(phone__icontains=query) | \
                   Contact.objects.filter(email__icontains=query)
    else:
        contacts = Contact.objects.all()

    return render(request, 'contacts/contact_list.html', {
        'contacts': contacts
    })

def add_contact(request):

    if request.method == 'POST':

        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('contact_list')

    else:

        form = ContactForm()

    return render(request, 'contacts/add_contact.html', {
        'form': form
    })

# EDIT CONTACT
def edit_contact(request, id):

    contact = get_object_or_404(Contact, id=id)

    if request.method == 'POST':

        form = ContactForm(request.POST, instance=contact)

        if form.is_valid():
            form.save()
            return redirect('contact_list')

    else:

        form = ContactForm(instance=contact)

    return render(request, 'contacts/edit_contact.html', {
        'form': form
    })

def delete_contact(request, id):

    contact = get_object_or_404(Contact, id=id)

    contact.delete()

    return redirect('contact_list')

def contact_detail(request, id):
    contact = get_object_or_404(Contact, id=id)
    return render(request, 'contacts/contact_detail.html', {'contact': contact})
