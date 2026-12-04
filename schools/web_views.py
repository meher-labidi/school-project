from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import School

class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_school_admin

class SchoolListView(LoginRequiredMixin, ListView):
    model = School
    template_name = "schools/school_list.html"

class SchoolDetailView(LoginRequiredMixin, DetailView):
    model = School
    template_name = "schools/school_detail.html"

class SchoolCreateView(AdminRequiredMixin, CreateView):
    model = School
    fields = ["name", "address", "student_count"]
    template_name = "schools/school_form.html"
    success_url = reverse_lazy("school-list")

class SchoolUpdateView(AdminRequiredMixin, UpdateView):
    model = School
    fields = ["name", "address", "student_count"]
    template_name = "schools/school_form.html"
    success_url = reverse_lazy("school-list")

class SchoolDeleteView(AdminRequiredMixin, DeleteView):
    model = School
    template_name = "schools/school_confirm_delete.html"
    success_url = reverse_lazy("school-list")