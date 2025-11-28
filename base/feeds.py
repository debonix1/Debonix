from django.contrib.syndication.views import Feed
from django.urls import reverse

from albums.models import AlbumsPage, Artist, AlbumsIndexPage
from blog.models import BlogPage, Author, BlogIndexPage
from singles.models import SinglesPage, Artist, SinglesIndexPage

class LatestSinglesFeed(Feed):
    title = "Starvin TY site news"
    link = "rss-feed/"
    description = "New singles and additions to Starvin TY website."

    def items(self):
        return SinglesPage.objects.order_by("-date")[:5]

    #def item_link(self):
        #return SinglesPage.objects.all().order_by("-date")

    def singles_introduction(self, singlespage):
        return singlespage.intro

    def singles_description(self, singlespage):
        return singlespage.body

    # item_link is only needed if SongsItem has no get_absolute_url method.
    #def item_link(self, singlespage):
        #return reverse("singlespage", args=[singlespage.pk])

class LatestAlbumsFeed(Feed):
    title = "Starvin TY site news"
    link = "rss-feed/"
    description = "Album updates and additions to Starvin TY website."

    def items(self):
        return AlbumsPage.objects.order_by("-date")[:5]

    #def item_link(self):
        #return AlbumsPage.objects.all().order_by("-date")

    def albumspage_introduction(self, singlespage):
        return albumspage.intro

    def albumspage_description(self, albumspage):
        return albumspage.body

    # item_link is only needed if SongsItem has no get_absolute_url method.
    #def item_link(self, albumspage):
       # return reverse("albumspage", args=[albumspage.pk])

class LatestBlogPageFeed(Feed):
    title = "Starvin TY site news"
    link = "rss-feed/"
    description = "Updates on changes and additions to Starvin TY website."

    def items(self):
        return BlogPage.objects.order_by("-date")[:5]

    #def item_link(self):
        #return BlogPage.objects.all().order_by("-date")

    def blogpage_headline(self, blogpage):
        return blogpage.intro

    def blogpage_body(self, blogpage):
        return blogpage.body

    # item_link is only needed if BlogPage has no get_absolute_url method.
   # def item_link(self, blogpage):
        #return blogpage.get_absolute_url()

