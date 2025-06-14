from .forms import UserCreateForm,UserEditForm,UserPermissionForm
from django.contrib.auth import get_user_model,authenticate,login,logout
from django.views.generic import DetailView,CreateView,UpdateView,ListView
from django.contrib.auth.mixins import LoginRequiredMixin,PermissionRequiredMixin,UserPassesTestMixin
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from .permissions import RoleRequiredMixin
# Create your views here.

User = get_user_model()

# ---- Start LOGIN  ----
class CustomLoginView(LoginView):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('product:home')  # Redirect to home or dashboard
        return super().dispatch(request, *args, **kwargs)
    
# ---- End LOGIN  ----

# ---- Start Registration  ----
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

# ---- End Registration  ----


# ---- Start Profile  ----
class UserProfileDetail(LoginRequiredMixin,UserPassesTestMixin,DetailView):
    model = User
    template_name = 'authentication/profile.html'
    context_object_name = 'user'

    def test_func(self):
        # Get the user object being viewed
        user = self.get_object()
        # Allow access if the requesting user is the same as the profile user or is an admin
        return self.request.user == user or self.request.user.role == 'admin'


class UserProfileEdit(LoginRequiredMixin,UserPassesTestMixin,UpdateView):
    model = User
    form_class = UserEditForm
    template_name = 'authentication/profile_edit.html'

    def test_func(self):
        # Get the user object being viewed
        user = self.get_object()
        # Allow access if the requesting user is the same as the profile user or is an admin
        return self.request.user == user or self.request.user.role == 'admin'

    def get_context_data(self, **kwargs):
    # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['profile_eidt_form'] = context.pop('form')
        return context

    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        return reverse_lazy('accounts:profile', kwargs={'pk': self.object.pk})
    
# ---- End Profile  ----

# ---- Start User Control ----

class UserList(RoleRequiredMixin,ListView):
    model = User
    template_name = 'users/users_list.html'
    context_object_name = 'users'
    required_roles = ['admin']
    ordering = 'role'


class UserDetailUpdate(RoleRequiredMixin,UpdateView):
    model = User
    form_class = UserPermissionForm
    template_name = 'users/users_detail_update.html'
    context_object_name = 'users'
    required_roles = ['admin']
    
    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['users_detail_update_form'] = context.pop('form')  
        context['user'] = self.get_object()
        return context
    
    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        return reverse_lazy('accounts:users')



# ---- End User Control ----