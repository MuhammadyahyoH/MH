from django.urls import path

from blogs.views import blog_page_view, blog_detail_page_view

app_name = 'blogs'

urlpatterns = [
    path('', blog_page_view, name='blog'),
    path('blogs/blog-detail/', blog_detail_page_view, name='blog-detail')
]