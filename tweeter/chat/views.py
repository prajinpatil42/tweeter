from django.shortcuts import render
from .models import Tweet
from .forms import TweetForm, UserRegistrationForm
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.db.models import Q



# Create your views here.
# Function protect or Wrap by Decorator

def index(request):
    return render(request,'index.html')


# def tweet_list(request):
#    tweets =  Tweet.objects.all().order_by('-created_at')
#    return render(request,'tweet_list.html',{'tweets':tweets})

@login_required
def tweet_create(request):
    if request.method == "POST":
        form =   TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit = False) # do not want to save in database
            tweet.user = request.user # har request has user
            tweet.save()  # datbase ke ander tweet save ho gaya
            return redirect('tweet_list')
    else:
        form = TweetForm()
    return render(request,'tweet_form.html',{'form':form})

@login_required
def tweet_delete(request,tweet_id):
    tweet= get_object_or_404(Tweet,pk=tweet_id,user= request.user)

    if request.method == 'POST':
        tweet.delete()
        return redirect('tweet_list')
    return render(request,'tweet_confirm.html',{'tweet':tweet})

@login_required
def tweet_edit(request, tweet_id):
    tweet = get_object_or_404(Tweet,pk=tweet_id ,user=request.user)
    if request.method == "POST":
        form =   TweetForm(request.POST, request.FILES,instance=tweet)
        if form.is_valid(): # for security
            tweet = form.save(commit = False) # do not want to save in database
            tweet.user = request.user # har request has user
            tweet.save()  # datbase ke ander tweet save ho gaya
            return redirect('tweet_list')
    else:
        form = TweetForm(instance=tweet) # form ko prefill karna chahta hu
    return render(request,'tweet_form.html',{'form':form})

def register(request):
        if request.method == "POST":
            form = UserRegistrationForm(request.POST)
            if form.is_valid():
                user = form.save(commit=False)
                # clean method imp chechking
                user.set_password(form.cleaned_data['password1'])
                user.save()
                login(request,user)
                return redirect('tweet_list')
        else:
            form = UserRegistrationForm()
        return render(request,'registration/register.html',{'form':form})



def tweet_list(request):
    query = request.GET.get('q')

    if query:
        tweets = Tweet.objects.filter(
            Q(text__icontains=query) |
            Q(user__username__icontains=query)
        )
    else:
        tweets = Tweet.objects.all()

    return render(request, 'tweet_list.html', {
        'tweets': tweets
    })