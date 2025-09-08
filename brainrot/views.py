from django.http import HttpResponse
from .models import Question
from django.shortcuts import render
from django.shortcuts import get_object_or_404

def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    context = {"latest_question_list": latest_question_list}
    # Fill a context and return an HttpResponse object with the result of the rendered template.
    # The render() function takes the request object as its first argument, 
    # a template name as its second argument and a dictionary as its optional third argument. 
    return render(request, "brainrot/index.html", context)

def detail(request, question_id):
    # Helper function to maintain loose coupling, as we don't want to catch exceptions at this level (View layer)
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "brainrot/detail.html", {"question": question})

def results(request, question_id):
    response = "You're looking at the results of question %s."
    return HttpResponse(response % question_id)


def vote(request, question_id):
    return HttpResponse("You're voting on question %s." % question_id)