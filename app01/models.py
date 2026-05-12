from django.db import models

class ContactUs(models.Model):
    name = models.CharField(max_length=25)
    email = models.EmailField()
    subject = models.CharField(max_length=30)
    message = models.TextField()
    
    class Meta:
        verbose_name_plural = "Contact Us"
    
    def __str__(self):
        return f"{self.name} with the subject {self.subject}"


class HeroSection(models.Model):
    background_image = models.ImageField(upload_to='hero_images/')
    title = models.CharField(max_length=255)
    description = models.TextField()
    button_text = models.CharField(max_length=50, default='About Us')

    def __str__(self):
        return self.title
    
class Client(models.Model):
    logo = models.ImageField(upload_to='client_logos/')
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class FAQ(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()

    def __str__(self):
        return self.question
    
    
class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    image = models.ImageField(upload_to='testimonials/')
    rating = models.PositiveSmallIntegerField(default=5)  # Number of stars
    quote = models.TextField()

    def __str__(self):
        return self.name

