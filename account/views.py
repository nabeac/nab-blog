from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from django.contrib import messages
from django.contrib.auth.views import LoginView, PasswordChangeView
from django.contrib.auth import authenticate, login
from .models import User
from .forms import ProfileForms
from django.contrib.auth.mixins import LoginRequiredMixin
from .mixins import (
    FieldsMixin,
    FormValidMixin,
    AuthorAccessMixin,
    AuthorsAccessMixin,
    SuperuserAccessMixin,
)
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)
from blog.models import Article

# Create your views here.

# decorators for views function
# @login_required
# def home(request):
#     return render(request, 'registration/home.html')


class ArticleList(AuthorsAccessMixin, ListView):
    template_name = 'registration/home.html'

    def get_queryset(self):
        if self.request.user.is_superuser:
            return Article.objects.all()
        else:
            return Article.objects.filter(author=self.request.user)
        
class ArticleCreate(AuthorsAccessMixin, FormValidMixin, FieldsMixin, CreateView):
    model = Article
    template_name = 'registration/article-create-update.html'


class ArticleUpdate(AuthorAccessMixin, FormValidMixin, FieldsMixin, UpdateView):
    model = Article
    template_name = 'registration/article-create-update.html'

class Profile(LoginRequiredMixin ,UpdateView):
    model = User
    form_class = ProfileForms
    template_name = 'registration/profile.html'
    success_url = reverse_lazy('account:profile')

    def get_object(self):
        return User.objects.get(pk = self.request.user.pk)
    
    def get_form_kwargs(self):
        kwargs = super(Profile, self).get_form_kwargs()
        kwargs.update({
            'user': self.request.user
        })
        return kwargs
    
# class Login(LoginView):
#     redirect_field_name = None
#     template_name = 'account/login.html'

#     def get_success_url(self):
#         user = self.request.user
#         if user.is_superuser or user.is_author:
#             return reverse_lazy("admin:index")
#         else:
#             return reverse_lazy("blog:home")
    
from django.contrib.auth.forms import AuthenticationForm

def login_view(request):
    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            if user.is_superuser or user.is_author:
                return redirect("admin:index")

            return redirect("blog:home")

    return render(request, "account/login.html", {"form": form})


class ArticleDelete(SuperuserAccessMixin, DeleteView):
    model = Article
    success_url = reverse_lazy('account:home')
    template_name = 'registration/article-confirm-delete.html'




from django.http import HttpResponse
from .forms import SignupForm
from django.contrib.sites.shortcuts import get_current_site
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.template.loader import render_to_string
from .tokens import account_activation_token
from django.core.mail import EmailMessage

# class Register(CreateView):
#     form_class = SignupForm
#     template_name = 'registration/register.html'

#     def form_valid(self, form):
#         if form.is_valid():
#             user = form.save(commit=False)
#             user.is_active = False
#             user.save()
#             current_site = get_current_site(self.request)
#             mail_subject = 'فعال سازی اکانت'
#             message = render_to_string('registration/activate_account.html', {
#                 'user': user,
#                 'domain': current_site.domain,
#                 'uid':urlsafe_base64_encode(force_bytes(user.pk)),
#                 'token':account_activation_token.make_token(user),
#             })
#             to_email = form.cleaned_data.get('email')
#             email = EmailMessage(
#                         mail_subject, message, to=[to_email]
#             )
#             email.send()
#             return HttpResponse('<a href="/login">ورود</a> لینک فعال سازی به ایمیل شما ارسال شد ')
        
# def activate(request, uidb64, token):
#     try:
#         uid = force_str(urlsafe_base64_decode(uidb64))
#         user = User.objects.get(pk=uid)
#     except(TypeError, ValueError, OverflowError, User.DoesNotExist):
#         user = None
#     if user is not None and account_activation_token.check_token(user, token):
#         user.is_active = True
#         user.save()
#         return HttpResponse('فعال سازی با موفقیت انجام شد برای ورود <a href="/login">کلیک</a> کنید')
#     else:
#         return HttpResponse('لینک فعال سازی شماا منقضی شده!')


User = get_user_model()

def signup(request):
    if request.method == "POST":
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if not all([full_name, email, password]):
            messages.error(request, "تمام فیلدها لازم هستند.")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "این ایمیل قبلاً ثبت شده است.")
            return redirect("register")

        user = User.objects.create(
            username=email,
            first_name=full_name,
            email=email,
            password=make_password(password),
            is_staff=True,   # اتوماتیک فعال
            is_active=True,  # اگر لازم نداری خاموشش نکن
        )

        messages.success(request, "ثبت‌نام با موفقیت انجام شد.")
        return redirect("login")

    return render(request, "account/signup.html") 

from django.contrib.auth import logout
def logout_view(request):
    logout(request)
    return redirect(request.GET.get('next'))