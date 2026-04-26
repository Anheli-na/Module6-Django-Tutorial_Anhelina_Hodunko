from django.shortcuts import render

def post_list(request):
    posts = [
        {'title': 'First Post', 'text': 'Hello Django!'},
        {'title': 'Second Post', 'text': 'This is dynamic data.'},
        {'title': 'Third Post', 'text': 'Templates are working!'}
    ]
    return render(request, 'blog/post_list.html', {'posts': posts})