from django.shortcuts import render, redirect, get_object_or_404
from .forms import IDCardForm
from .models import IDCard


def create_id(request):
    if request.method == 'POST':
        form = IDCardForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save()
            return redirect('view_id', pk=obj.pk)
    else:
        form = IDCardForm()

    return render(request, 'create_id.html', {'form': form})


def view_id(request, pk):
    card = get_object_or_404(IDCard, pk=pk)
    return render(request, 'view_id.html', {'card': card})


def all_ids(request):
    cards = IDCard.objects.all().order_by('-id')
    return render(request, 'all_ids.html', {'cards': cards})