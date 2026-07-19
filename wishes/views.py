from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Wish
from .forms import WishForm


@login_required
def add_wish(request):

    if request.method == 'POST':

        form = WishForm(request.POST)

        if form.is_valid():

            wish = form.save(commit=False)

            wish.user = request.user

            wish.save()

            return redirect('wish_list')

    else:

        form = WishForm()

    return render(
        request,
        'add_wish.html',
        {'form': form}
    )


@login_required
@login_required
def wish_list(request):

    current_wishes = Wish.objects.filter(
        user=request.user,
        status='pending'
    )

    achieved_wishes = Wish.objects.filter(
        user=request.user,
        status='achieved'
    )

    return render(
        request,
        'wish_list.html',
        {
            'current_wishes': current_wishes,
            'achieved_wishes': achieved_wishes
        }
    )


@login_required
def update_wish_status(request, wish_id):

    wish = get_object_or_404(
        Wish,
        id=wish_id,
        user=request.user
    )

    if request.method == 'POST':

        status = request.POST.get('status')

        if status in ['pending', 'achieved']:

            wish.status = status

            wish.save()

    return redirect('wish_list')


@login_required
def edit_wish(request, wish_id):

    wish = get_object_or_404(
        Wish,
        id=wish_id,
        user=request.user
    )

    if request.method == 'POST':

        wish.status = request.POST.get('status')

        wish.save()

        return redirect('wish_list')

    return render(
        request,
        'edit_wish.html',
        {'wish': wish}
    )