from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.urls import reverse
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.core.mail import EmailMultiAlternatives


def send_verification_email(request, user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    activation_link = request.build_absolute_uri(
        reverse("activate", kwargs={"uidb64": uid, "token": token})
    )

    html_content = render_to_string(
        "emails/account_activation.html",
        {
            "user": user,
            "activation_link": activation_link,
        },
    )
    text_content = strip_tags(html_content)

    email = EmailMultiAlternatives(
        subject="Activate your account",
        body=text_content,
        from_email="noreply@yourdomain.com",
        to=[user.email],
    )
    email.attach_alternative(html_content, "text/html")
    email.send(fail_silently=False)
