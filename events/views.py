from django.shortcuts import render
from .forms import EventRegistrationForm


def register_event(request):

    form = EventRegistrationForm(request.POST or None)

    if request.method == 'POST':

        if form.is_valid():
            form.save()

            return render(request, 'events/success.html')

    context = {
        'form': form
    }

    return render(request, 'events/register.html', context)