from .forms import UserCreateForm,UserEditForm
from django.contrib.auth import get_user_model,authenticate,login
from django.views.generic import DetailView,CreateView,UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin,PermissionRequiredMixin
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect

# Create your views here.

User = get_user_model()

def my_login(request):
    if request.user.is_authenticated():
        return redirect('product:home')
    else:
        return login(request, 'template/login.html')

class CustomLoginView(LoginView):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('product:home')  # Redirect to home or dashboard
        return super().dispatch(request, *args, **kwargs)

class UserCreate(CreateView):
    model = User
    form_class = UserCreateForm  
    template_name = "registration/register.html"
    success_url = reverse_lazy('product:home')

    def form_valid(self, form):
        # Save the form first
        response = super().form_valid(form)
        
        # Get the username and password from the form
        username = form.cleaned_data.get('username')
        password = form.cleaned_data.get('password1')
        
        # Authenticate and login the user
        user = authenticate(
            self.request,
            username=username,
            password=password
        )
        if user is not None:
            login(self.request, user)
        
        return response

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['user_form'] = context.get('form')  
        return context


# Remove it to improve and secure the code 
# def user_create(request):
#     if request.method == 'POST':
#         user_form = UserCreateForm(request.POST,request.FILES)
#         if user_form.is_valid():
#             username = user_form.cleaned_data['username']
#             raw_password = user_form.cleaned_data['password1']
#             user = user_form.save(commit=False)
#             user.set_password(raw_password)
#             user.save()
#             userd = authenticate(
#                 request,
#                 username=username,
#                 password=raw_password
#             )
#             if user is not None:
#                 login(request, userd)
#                 return redirect(reverse("product:home"))
#     else:
#         user_form = UserCreateForm()

#     context ={'user_form':user_form}
#     return render(request, "registration/register.html", context)


class UserProfileDetail(LoginRequiredMixin,DetailView):
    model = User
    template_name = 'authentication/profile.html'
    context_object_name = 'user'


class UserProfileEdit(LoginRequiredMixin,UpdateView):
    model = User
    form_class = UserEditForm
    template_name = 'authentication/profile_edit.html'

    def get_context_data(self, **kwargs):
    # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['profile_eidt_form'] = context.pop('form')
        return context

    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        return reverse_lazy('accounts:profile', kwargs={'pk': self.object.pk})
