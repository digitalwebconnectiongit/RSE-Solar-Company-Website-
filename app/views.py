import json
from django.core.mail import send_mail, EmailMessage
from django.shortcuts import render
from django.conf import settings
from email_validator import validate_email, EmailNotValidError
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Blogs, Comments
from .models import Blogs
from django.shortcuts import render
from django.core.mail import EmailMessage
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Comments  # Make sure your Comments model is correctly imported
import requests



def base(request):
    return render(request, 'base.html')

def new_home_page(request):
    return render(request, 'index1.html')
    
    

def send(request):
    reviwes = UserComments.objects.all().order_by('-date')[:6]
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        message = request.POST.get('message')
        recaptcha_response = request.POST.get('g-recaptcha-response')

        if not (full_name and email and mobile and message and recaptcha_response):
            return render(request, 'contact.html', {'error': 'All fields, including reCAPTCHA, are required!'})

        # Validate email using email-validator library
        try:
            validate_email(email)
        except EmailNotValidError as e:
            return render(request, 'index1.html', {'error': str(e)})

        # Verify reCAPTCHA
        recaptcha_url = 'https://www.google.com/recaptcha/api/siteverify'
        recaptcha_secret = '6LecsNoqAAAAAFV24uX_fe8Q4NEuzpDWhxJW2N68'
        recaptcha_data = {'secret': recaptcha_secret, 'response': recaptcha_response}
        recaptcha_verify = requests.post(recaptcha_url, data=recaptcha_data)
        recaptcha_result = recaptcha_verify.json()

        if not recaptcha_result.get('success'):
            return render(request, 'index1.html', {'error': 'Invalid reCAPTCHA. Please try again.'})

        # Compose HTML Email Body with styled content
        subject = f"Feedback from {full_name}"
        body = f"""
        <html>
        <body style='margin:0 auto'>
            <div style="font-family: Arial, sans-serif; color: #333;">
                <img src='https://static.wixstatic.com/media/a2a66b_c44b8f1b69aa45718fc476023b22d8fc~mv2.png/v1/fill/w_206,h_105,al_c,q_85,usm_0.66_1.00_0.01,enc_avif,quality_auto/Rising_edited.png'>
                <h2 style="color: #4CAF50;">Feedback Received</h2>
                
                <div style="margin-bottom: 20px;">
                    <strong>Name:</strong> {full_name}
                </div>
                
                <div style="margin-bottom: 20px;">
                    <strong>Email:</strong> {email}
                </div>
                
                <div style="margin-bottom: 20px;">
                    <strong>Mobile:</strong> {mobile}
                </div>
                
                <div style="margin-bottom: 20px;">
                    <strong>Message:</strong><br>
                    <p>{message}</p>
                </div>
                
                <div style="margin-top: 30px;">
                    <a href="mailto:{email}" style="background-color: #4CAF50; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px;">Reply to this Feedback</a>
                </div>
            </div>
        </body>
        </html>
        """
        recipient = 'yzdreammasti1515@gmail.com'

        try:
            # Use EmailMessage to set Reply-To header and HTML body
            email_message = EmailMessage(
                subject,
                body,
                settings.EMAIL_HOST_USER,  # From your configured email
                [recipient],
                headers={'Reply-To': email},  # Use form email in Reply-To
            )
            email_message.content_subtype = "html"  # Ensure content is HTML
            email_message.send(fail_silently=False)

            return render(request, 'index1.html', {'success': 'Message sent successfully!'})
        except Exception as e:
            return render(request, 'index1.html', {'error': f'Failed to send the message. Error: {str(e)}'})

    return render(request, 'index1.html' , {'reviwes':reviwes})




def about_us(request):
    return render(request, 'about_us1.html')

def careers(request):
    return render(request, 'careers.html')

def faq(request):
    return render(request, 'faq.html')


def hybrid_solor(request):
    return render(request, 'hybrid-solar.html')

def our_guarantee_page(request):
    return render(request, 'our_guarantee_page.html')


def service_one(request):
    return render(request, 'service_one.html')

def solar_monitoring_page(request):
    return render(request, 'solar_monitoring_page.html')

def why_rising_sun(request):
    return render(request, 'why_rising_sun.html')

from django.shortcuts import render
from .models import UserComments

def review_page(request):
    all_review = UserComments.objects.all()[:4]  # Show only the first 4 reviews
    return render(request, 'review_page.html', {'all_review': all_review, 'range': range(1, 6)})

def fetch_all_reviews(request):
    if request.method == 'GET':
        all_reviews = UserComments.objects.all().values('user_name', 'date', 'reviews', 'comment_text')
        return JsonResponse(list(all_reviews), safe=False)
    
from django.http import JsonResponse
from django.utils.timezone import now
from .models import UserComments

def submit_review(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_name = data.get('user_name')
        comment_text = data.get('comment_text')
        reviews = int(data.get('reviews', 0))
        
        if user_name and comment_text and reviews:
            UserComments.objects.create(
                user_name=user_name,
                comment_text=comment_text,
                date=now(),
                reviews=reviews,
            )
            return JsonResponse({'message': 'Review submitted successfully!'}, status=200)
        return JsonResponse({'message': 'Invalid data'}, status=400)
    return JsonResponse({'message': 'Invalid request method'}, status=405)



def careers_page(request):
    return render(request, 'careers_page.html')

def certified_installer_page(request):
    return render(request, 'certified_installer_page.html')


# def blogs_page(request):
#     all_blogs = Blogs.objects.all()
#     return render(request, 'blogs.html', {'all_blogs': all_blogs})

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from .models import Blogs, Comments

@csrf_exempt
def add_comment(request):
    if request.method == "POST":
        blog_slug = request.POST.get("blog_slug")
        user_name = request.POST.get("name")
        comment_text = request.POST.get("comment")

        # Fetch the blog
        blog = get_object_or_404(Blogs, blog_slug=blog_slug)

        # Save the comment
        Comments.objects.create(blog=blog, user_name=user_name, comment_text=comment_text)

        # Update the comment count
        blog.blog_comments_count = blog.comments.count()
        blog.save()

        return JsonResponse({
            "message": "Comment added successfully",
            "new_comment_count": blog.blog_comments_count,
        })
    return JsonResponse({"error": "Invalid request"}, status=400)


def blogs_page(request):
    all_blogs = Blogs.objects.all().order_by('-blog_date')  # Order by latest date
    return render(request, 'blogs.html', {'all_blogs': all_blogs})


from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Blogs
from .models import Comments  # Ensure you have a Comments model

def blog_detail(request, blog_slug):
    blog = get_object_or_404(Blogs, blog_slug=blog_slug)
    comments = blog.comments.all().order_by('-created_at')
   

    if request.method == "POST":
        user_name = request.POST.get("name")
        comment_text = request.POST.get("comment")
        Comments.objects.create(blog=blog, user_name=user_name, comment_text=comment_text)

        # Update the comment count
        blog.blog_comments_count = blog.comments.count()
        blog.save()

        return render(request, 'blog_detail.html', {
            'blog': blog,
            'comments': comments,
            'message': "Comment added successfully!",
        })

    return render(request, 'blog_detail.html', {
        'blog': blog,
        'comments': comments,
    })



def ev_charging(request):
    return render(request, 'ev_charging.html')


def demo(request):
    return render(request, 'demo.html')


def projects(request):
    return render(request, 'projects.html')


def learning_center(request):
    return render(request, 'learning_center.html')

from django.core.mail import EmailMessage
from django.conf import settings
from email_validator import validate_email, EmailNotValidError
import requests
from django.shortcuts import render

from django.shortcuts import render
from django.core.mail import EmailMessage
from django.conf import settings
from email_validator import validate_email, EmailNotValidError
import requests

def contact(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        message = request.POST.get('message')
        recaptcha_response = request.POST.get('g-recaptcha-response')

        if not (full_name and email and mobile and message and recaptcha_response):
            return render(request, 'contact.html', {'error': 'All fields, including reCAPTCHA, are required!'})

        # Validate email
        try:
            validate_email(email)
        except EmailNotValidError as e:
            return render(request, 'contact.html', {'error': str(e)})

        # reCAPTCHA verification
        recaptcha_url = 'https://www.google.com/recaptcha/api/siteverify'
        recaptcha_secret = '6LdVh2MrAAAAAL4FsVb1VClbiNjAcAAiZkTmu_TS'
        recaptcha_data = {'secret': recaptcha_secret, 'response': recaptcha_response}
        recaptcha_response = requests.post(recaptcha_url, data=recaptcha_data)
        recaptcha_result = recaptcha_response.json()

        if not recaptcha_result.get('success'):
            return render(request, 'contact.html', {'error': 'Invalid reCAPTCHA. Please try again.'})

        # Compose email
        subject = f"Hello {full_name}, thanks for contacting RisingSun!"
        body = f"""
        <html>
        <body>
            <div style="font-family: Arial, sans-serif; color: #333;">
                <img src='https://static.wixstatic.com/media/a2a66b_c44b8f1b69aa45718fc476023b22d8fc~mv2.png/v1/fill/w_206,h_105,al_c,q_85,usm_0.66_1.00_0.01,enc_avif,quality_auto/Rising_edited.png'>
                <h2 style="color: #4CAF50;">Thank you for your message!</h2>
                <p>We’ve received your message and will get back to you soon.</p>
                <hr>
                <p><strong>Name:</strong> {full_name}</p>
                <p><strong>Email:</strong> {email}</p>
                <p><strong>Mobile:</strong> {mobile}</p>
                <p><strong>Message:</strong><br>{message}</p>
                <hr>
                <p>This is an automated confirmation. You do not need to reply.</p>
            </div>
        </body>
        </html>
        """

        try:
            email_msg = EmailMessage(
                subject,
                body,
                settings.EMAIL_HOST_USER,  # sender
                [email],  # recipient (user)
                headers={'Reply-To': settings.EMAIL_HOST_USER},
            )
            email_msg.content_subtype = "html"
            email_msg.send(fail_silently=False)
            return render(request, 'contact.html', {'success': 'Message sent to your email successfully!'})
        except Exception as e:
            return render(request, 'contact.html', {'error': f'Failed to send the message: {str(e)}'})

    return render(request, 'contact.html')




def on_grid_system(request):
    return render(request, 'on_grid_system.html')

def project_detail(request):
    return render(request, 'project_detail.html')

def demo(request):
    return render(request, 'demo.html')

def Industrial_service(request):
    return render(request, 'Industrial_service.html')

def Commercial_Solar_Solutions(request):
    return render(request, 'Commercial_Solar_Solutions.html')


def Residential_Solar_Solutions(request):
    return render(request, 'Residential_Solar_Solutions.html')


from django.shortcuts import render
from django.core.mail import EmailMessage
from django.conf import settings
from email_validator import validate_email, EmailNotValidError
import requests

def rse_landing_page(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        recaptcha_response = request.POST.get('g-recaptcha-response')

        # Check all fields
        if not (full_name and email and phone and message and recaptcha_response):
            return render(request, 'rse_landing_page.html', {'error': 'All fields including reCAPTCHA are required.'})

        # Validate email
        try:
            validate_email(email)
        except EmailNotValidError as e:
            return render(request, 'rse_landing_page.html', {'error': str(e)})

        # reCAPTCHA verification
        recaptcha_secret = '6LdVh2MrAAAAAL4FsVb1VClbiNjAcAAiZkTmu_TS'
        recaptcha_verify = requests.post(
            'https://www.google.com/recaptcha/api/siteverify',
            data={'secret': recaptcha_secret, 'response': recaptcha_response}
        )
        result = recaptcha_verify.json()
        if not result.get('success'):
            return render(request, 'rse_landing_page.html', {'error': 'reCAPTCHA verification failed. Please try again.'})

        # Compose email
        subject = f"RSE Landing Page Enquiry from {full_name}"
        body = f"""
        <html>
        <body>
            <div style="font-family: Arial, sans-serif;">
                <h2>New Landing Page Enquiry</h2>
                <p><strong>Name:</strong> {full_name}</p>
                <p><strong>Email:</strong> {email}</p>
                <p><strong>Phone:</strong> {phone}</p>
                <p><strong>Message:</strong><br>{message}</p>
            </div>
        </body>
        </html>
        """

        try:
            email_msg = EmailMessage(
                subject,
                body,
                settings.EMAIL_HOST_USER,
                [email],  # also add your admin email if needed
                headers={'Reply-To': email}
            )
            email_msg.content_subtype = "html"
            email_msg.send(fail_silently=False)
            return render(request, 'rse_landing_page.html', {'success': 'Thank you! We’ll get back to you shortly.'})
        except Exception as e:
            return render(request, 'rse_landing_page.html', {'error': f'Email sending failed: {str(e)}'})

    return render(request, 'rse_landing_page.html')
