from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from achievements.models import Achievement, Category
from .forms import AchievementForm
from collections import defaultdict


def home(request):
    return render(request, 'home.html')


@login_required
def dashboard(request):

    achievements = Achievement.objects.filter(
        user=request.user
    ).order_by('-achievement_date')

    total_achievements = achievements.count()

    recent_wins = achievements[:5]

    travel_count = achievements.filter(
        category__name='Travel'
    ).count()

    career_count = achievements.filter(
        category__name='Career'
    ).count()

    personal_count = achievements.filter(
        category__name='Personal'
    ).count()

    categories = Category.objects.all()

    category_data = []

    for category in categories:

        count = Achievement.objects.filter(
            user=request.user,
            category=category
        ).count()

        category_data.append(
            {
                'name': category.name,
                'count': count
            }
        )

    return render(
        request,
        'dashboard.html',
        {
            'total_achievements': total_achievements,
            'travel_count': travel_count,
            'career_count': career_count,
            'personal_count': personal_count,
            'recent_wins': recent_wins,
            'achievements': achievements,
            'category_data': category_data
        }
    )


@login_required
def add_achievement(request):

    if request.method == 'POST':
        form = AchievementForm(request.POST)
        if form.is_valid():

            achievement = form.save(commit=False)
            achievement.user = request.user
            achievement.save()
            return redirect('achievement_list')

    else:

        form = AchievementForm()

    return render(
        request,
        'add_achievement.html',
        {'form': form}
    )



@login_required
def achievement_list(request):

    achievements = Achievement.objects.filter(user=request.user).order_by('-achievement_date')

    query = request.GET.get('q')

    if query:
        achievements = achievements.filter(
            title__icontains=query
        )

    categories = Category.objects.all()

    category_id = request.GET.get('category')

    if category_id:
        achievements = achievements.filter(
            category_id=category_id
        )

    return render(
        request,
        'achievement_list.html',
        {
            'achievements': achievements,
            'categories': categories
        }
    )



@login_required
def timeline(request):

    achievements = Achievement.objects.filter(user=request.user).order_by('-achievement_date')

    timeline_data = defaultdict(list)

    for achievement in achievements:

        year = achievement.achievement_date.year

        timeline_data[year].append(
            achievement
        )

    return render(
        request,
        'timeline.html',
        {
            'timeline_data': dict(timeline_data)
        }
    )


@login_required
def edit_achievement(request, id):

    achievement = Achievement.objects.get(id=id,user=request.user)

    if request.method == 'POST':

        form = AchievementForm(
            request.POST,
            instance=achievement
        )

        if form.is_valid():

            form.save()

            return redirect(
                'achievement_list'
            )

    else:

        form = AchievementForm(
            instance=achievement
        )

    return render(
        request,
        'edit_achievement.html',
        {
            'form': form
        }
    )


@login_required
def delete_achievement(request, id):

    achievement = Achievement.objects.get(id=id,user=request.user)

    if request.method == 'POST':

        achievement.delete()

        return redirect(
            'achievement_list'
        )

    return render(
        request,
        'delete_achievement.html',
        {
            'achievement': achievement
        }
    )



@login_required
def profile(request):

    achievements = Achievement.objects.filter(
        user=request.user
    ).order_by('-achievement_date')

    total_achievements = achievements.count()

    recent_wins = achievements[:5]

    travel_count = achievements.filter(
        category__name='Travel'
    ).count()

    career_count = achievements.filter(
        category__name='Career'
    ).count()

    personal_count = achievements.filter(
        category__name='Personal'
    ).count()

    return render(
        request,
        'profile.html',
        {
            'total_achievements': total_achievements,
            'recent_wins': recent_wins,
            'travel_count': travel_count,
            'career_count': career_count,
            'personal_count': personal_count,
            'achievements': achievements
        }
    )