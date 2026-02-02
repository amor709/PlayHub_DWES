from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.generic import DetailView, CreateView, UpdateView, DeleteView, ListView

from .models import Juego, Resena

# Listado de juegos
class JuegoListView(ListView):
   model = Juego
   context_object_name = 'juegos' #eS juegos porque es una lista de juegos

class JuegoCreateView(LoginRequiredMixin, CreateView):
   model = Juego
   context_object_name = 'juego'
   success_url = reverse_lazy('listado_juegos')

class JuegoUpdateView(LoginRequiredMixin, UpdateView):
   model = Juego
   context_object_name = 'juego'
   fields = ['titulo', 'plataforma', 'descripcion']
   success_url = reverse_lazy('listado_juegos')

class JuegoDeleteView(LoginRequiredMixin, DeleteView):
    model = Juego
    context_object_name = 'juego'
    success_url = reverse_lazy('listado_juegos')


class ResenaListView(ListView):
    model = Resena
    context_object_name = 'resenas'
    template_name = 'resenas/listado.html'


class ResenaCreateView(LoginRequiredMixin, CreateView):
    model = Resena
    #form_class = ResenaForm
    success_url = reverse_lazy('listado_resenas')

    #def form_valid(self, form):
        # Asigna automáticamente el usuario logueado
    #    form.instance.usuario_username = self.request.user.username
    #    return super().form_valid(form)


class ResenaUpdateView(LoginRequiredMixin, UpdateView):
    model = Resena
    #form_class = ResenaForm
    success_url = reverse_lazy('listado_resenas')


class ResenaDeleteView(LoginRequiredMixin, DeleteView):
    model = Resena
    success_url = reverse_lazy('listado_resenas')



