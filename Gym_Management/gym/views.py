from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Member
from .forms import MemberForm


class MemberListView(ListView):
    model = Member
    template_name = 'gym/member_list.html'
    context_object_name = 'members'


class MemberCreateView(CreateView):
    model = Member
    form_class = MemberForm
    template_name = 'gym/member_form.html'
    success_url = reverse_lazy('member_list')


class MemberUpdateView(UpdateView):
    model = Member
    form_class = MemberForm
    template_name = 'gym/member_form.html'
    success_url = reverse_lazy('member_list')


class MemberDeleteView(DeleteView):
    model = Member
    template_name = 'gym/member_delete.html'
    success_url = reverse_lazy('member_list')