from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login,logout
from .models import Players_data
from .models import News
from .models import Team_data
from .models import UserProfile
from django.contrib.auth.decorators import login_required

# Create your views here.
def register_view(request):
    if request.method=="POST":
        form=UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            # Create a user profile for additional information
            profile = UserProfile.objects.create(user=user)
            
            # Get additional information from the form
            phone_number = request.POST.get('phone_number', '')
            city = request.POST.get('city', '')
            
            # Update profile with additional information
            if phone_number:
                profile.phone_number = phone_number
            if city:
                profile.city = city
            profile.save()
            
            # Don't login automatically, just redirect to login page
            # This allows the user to login with their new credentials
            return redirect('login?registered=true')
        else:
            return render(request, 'register.html', {'form': form})
    else:
        initial_data={'username':'','password1':'','password2':''}
        form=UserCreationForm(initial=initial_data)
        return render(request,'register.html',{'form':form})
def login_view(request):
    if request.method=="POST":
        form=AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            player = Players_data.objects.all()
            for player in player:
                login_users_ids = player.login_users
                login_users_ids.append(request.user.id)  # Add this user ID to the list
                player.login_users = login_users_ids
                player.save()
            return redirect('auction')
        else:
            return render(request, 'login.html', {'form': form})
         
    else:
        initial_data={'username':'','password':''}
        form=AuthenticationForm(initial=initial_data)
        return render(request,'login.html',{'form':form})
def dashboard_view(request):
    return render(request,'dashboard.html')
def logout_view(request):
    logout(request)
    return redirect('login')

from decimal import Decimal

@login_required
def bid_view(request):
    player = Players_data.objects.filter(repet__lt=1).first()
    
    if request.method == 'POST':
        # Check if the current user is already the highest bidder
        if player.c_team == request.user.username:
            return redirect('auction')
        else:
            increment_amount = Decimal('100000.00')
            player.c_price = player.next_price
            player.next_price += increment_amount
            player.c_team = request.user.username
            player.save()

            team = Team_data.objects.filter(name=request.user.username).first()
            if team:
                player.team_logo_bid = team.logo.url
            
            player.save()
            return redirect('auction')
    else:
        if player.sold_price>1:
            return redirect('sold')
        #return redirect('auction')
    
from django.contrib.auth.models import User

@login_required
def not_view(request):
    player = Players_data.objects.filter(repet__lt=1).first()
    if request.method == 'POST':
        not_interested_users_ids = player.not_interested_users
        login_users_ids = player.login_users

        # Check if the current user has already clicked "Not Interested"
        if request.user.id in not_interested_users_ids:
            return redirect('auction')

        # Add this user ID to the list
        if request.user.id in not_interested_users_ids:
            player.not_interested_users = not_interested_users_ids
            player.save()
        else:
            not_interested_users_ids.append(request.user.id)
            player.not_interested_users = not_interested_users_ids
            player.save()


        # Compare the lists
        if player.c_price>1:
        # Compare the lists
            if len(not_interested_users_ids) == (len(login_users_ids) - 1):
                if player.c_price>1:
                # All users have clicked "Not Interested"
                    player.sold_price = player.c_price
                    player.c_team = player.c_team
                    player.not_interested_users = []  # Clear the users who clicked
                    player.repet = 1
                    player.save()

                    team = Team_data.objects.filter(name=player.c_team).first()
                    team.ruppes -= player.c_price
                    team.save()

                    return redirect('sold')
                else:
                    player.unsold_type = 1
                    player.repet = 1
                    player.save()

                    return redirect('unsold')
            else:
                return redirect('auction')
        else:
            if len(not_interested_users_ids) == (len(login_users_ids)):
                player.unsold_type = 1
                player.repet = 1
                player.save()
                return redirect('unsold')
            else:
                return redirect('auction')

    else:
        return redirect('auction')
    
def sold_view(request):
    sold_players = Players_data.objects.filter(sold_price__gt=0).last()

    return render(request, 'sold.html', {'sold_players': sold_players})

def unsold_view(request):
    unsold_players = Players_data.objects.filter(unsold_type__gt=0).last()
    return render(request, 'unsold.html', {'unsold_players': unsold_players})

@login_required
def auction_view(request):
    # Get the first unsold player
    player = Players_data.objects.filter(repet__lt=1).first()

    user=request.user
    team = Team_data.objects.filter(name=user.username).first() if user else None
    return render(request, 'home.html', {'player': player, 'team':team,})

@login_required
def next_player_view(request):

    return redirect('auction')

def refresh_view(request):
    if request.method == 'POST':
        player_id = request.POST.get('player_id')
        player = get_object_or_404(Players_data, id=player_id)

        # Check if the player is sold or unsold
        if player.sold_price > 0:
            return redirect('sold')
        elif player.unsold_type > 0:
            return redirect('unsold')
        else:
            return redirect('auction')
    return redirect('auction')


def teaminfo(request):
    user=request.user
    print(f"Debug: User = {user}")
    print(f"Debug: Username = {user.username if user else 'None'}")
    
    players=Players_data.objects.filter(c_team=user.username)
    print(f"Debug: Players found = {players.count()}")
    
    team = Team_data.objects.filter(name=user.username).first() if user else None
    print(f"Debug: Team found = {team}")
    if team:
        print(f"Debug: Team name = {team.name}")
        print(f"Debug: Team ruppes = {team.ruppes}")
        print(f"Debug: Team ruppes type = {type(team.ruppes)}")
    
    # Calculate budget statistics with proper error handling
    if team and hasattr(team, 'ruppes') and team.ruppes is not None:
        total_budget = float(team.ruppes)
        print(f"Debug: Total budget calculated = {total_budget}")
    else:
        total_budget = 0
        print(f"Debug: Total budget set to 0 (team or ruppes not found)")
    
    # Calculate total spent safely
    try:
        total_spent = sum(float(player.sold_price) for player in players if player.sold_price and player.sold_price > 0)
        print(f"Debug: Total spent calculated = {total_spent}")
    except (TypeError, ValueError) as e:
        total_spent = 0
        print(f"Debug: Error calculating total spent: {e}")
    
    budget_remaining = total_budget - total_spent
    print(f"Debug: Budget remaining = {budget_remaining}")
    
    # Calculate budget status for styling
    budget_warning = budget_remaining < (total_budget * 0.2) if total_budget > 0 else False
    
    # Calculate player statistics by style safely
    try:
        batsmen_count = players.filter(style__icontains='Batsman').count()
        bowlers_count = players.filter(style__icontains='Bowler').count()
        all_rounders_count = players.filter(style__icontains='All-rounder').count()
        wicket_keepers_count = players.filter(style__icontains='Wicket-keeper').count()
    except:
        batsmen_count = 0
        bowlers_count = 0
        all_rounders_count = 0
        wicket_keepers_count = 0
    
    context = {
        "players": players,
        "team": team,
        "total_budget": total_budget,
        "total_spent": total_spent,
        "budget_remaining": budget_remaining,
        "budget_warning": budget_warning,
        "batsmen_count": batsmen_count,
        "bowlers_count": bowlers_count,
        "all_rounders_count": all_rounders_count,
        "wicket_keepers_count": wicket_keepers_count,
    }
    
    return render(request, 'teaminfo.html', context)

def news(request):
    # Get search query from GET parameters
    search_query = request.GET.get('search', '')
    
    # Start with all news
    news_queryset = News.objects.all()
    
    # Apply search filter if query exists
    if search_query:
        news_queryset = news_queryset.filter(headline__icontains=search_query)
    
    # Order by date (newest first)
    news_queryset = news_queryset.order_by('-date')
    
    context = {
        "news": news_queryset,
        "search_query": search_query,
        "total_results": news_queryset.count()
    }
    
    return render(request, 'News.html', context)
