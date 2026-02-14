from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from blog.models import Blog

def search_view(request):
    query = request.GET.get('s', '')
    if query:
        blog = Blog.objects.filter(title__icontains=query)
    else:
        blog = Blog.objects.none()
    return render(
        request,
        template_name="blog/blog_list.html",
        context = {
            'blog' : blog
        }
    )
        


def blog(request):
    if request.method == "GET":
        blog = Blog.objects.all()

    return render(
        request,
        template_name='blog/blog_list.html',
        context= {
            "blog" : blog
        }
    )

def blog_detail(request, id):
    if request.method == "GET":
        blog_id = get_object_or_404(Blog, id = id)

    return render(
        request,
        template_name='blog/blog_detail.html',
        context={
            "blog_id" : blog_id
        }
    )

def first_blog(request):
    if request.method == 'GET':
        return HttpResponse("First! What is Lorem Ipsum? Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley of type and scrambled it to make a type specimen book. It has survived not only five centuries, but also the leap into electronic typesetting, remaining essentially unchanged. It was popularised in the 1960s with the release of Letraset sheets containing Lorem Ipsum passages, and more recently with desktop publishing software like Aldus PageMaker including versions of Lorem Ipsum.")

def second_blog(request):
    if request.method == 'GET':
        return HttpResponse("Second! Why do we use it? It is a long established fact that a reader will be distracted by the readable content of a page when looking at its layout. The point of using Lorem Ipsum is that it has a more-or-less normal distribution of letters, as opposed to using 'Content here, content here', making it look like readable English. Many desktop publishing packages and web page editors now use Lorem Ipsum as their default model text, and a search for 'lorem ipsum' will uncover many web sites still in their infancy. Various versions have evolved over the years, sometimes by accident, sometimes on purpose (injected humour and the like).")

def third_blog(request):
    if request.method == 'GET':
        return HttpResponse('<img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTitnQZ08JK2CSKuoZkK8x4st_-nAK-dUTr6Q&s">')