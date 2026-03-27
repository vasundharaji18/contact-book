from django.shortcuts import render, redirect, get_object_or_404
from .models import Contact
from .forms import ContactForm

from django.contrib.auth.decorators import login_required

from django.core.paginator import Paginator

def contact_list(request):
    contacts = Contact.objects.all().order_by('-created_at')  # newest first
    paginator = Paginator(contacts, 5)  # 5 contacts per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'contacts/contact_list.html', {'contacts': page_obj})

@login_required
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
@login_required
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

@login_required
def delete_contact(request, id):

    contact = get_object_or_404(Contact, id=id)

    contact.delete()

    return redirect('contact_list')

@login_required
def contact_detail(request, id):
    contact = get_object_or_404(Contact, id=id)
    return render(request, 'contacts/contact_detail.html', {'contact': contact})
