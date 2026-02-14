from django.db import models

class Blog(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='blog/')
    description = models.TextField()

    TYPE_BLOG = (
        ("Education", "Education"),
        ("Travel", "Travel"),
        ("Hobby", "Hobby"),
        ("Sefl-improvement", "Self-improvement"),
        ("Happiness", "Happiness"),
        ("Ideas", "Ideas"),
        ("Plans", "Plans"),
        ("Future", "Future")
    )
    type_blog =  models.CharField(max_length=100, choices=TYPE_BLOG, default="Plans")
    created_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Post"
        verbose_name_plural = "Posts"
    
class Review(models.Model):
    review = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name="review")
    MARKS = (
        ("⭐", "⭐"),
        ("⭐⭐", "⭐⭐"),
        ("⭐⭐⭐", "⭐⭐⭐"),
        ("⭐⭐⭐⭐", "⭐⭐⭐⭐"),
        ("⭐⭐⭐⭐⭐", "⭐⭐⭐⭐⭐")
    )
    marks = models.CharField(max_length=200, choices=MARKS, default="⭐⭐⭐")
    text = models.TextField(verbose_name="Enter your comments")
    created_at = models.DateTimeField(auto_now_add=True)
    link = models.URLField(verbose_name="Enter your link here", null=True)

    def __str__(self):
        return f'{self.review} : {self.marks}'
    
    class Meta:
        verbose_name = "comment"
        verbose_name_plural = "comments"






    

