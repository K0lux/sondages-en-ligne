from django.views.generic import TemplateView
from django.shortcuts import get_object_or_404, redirect
from .models import Sondage, Option

# --- Liste des sondages ---
class SondageListView(TemplateView):
    template_name = 'sondages/list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sondages'] = Sondage.objects.all()
        return context


class SondageCreateView(TemplateView):
    template_name = 'sondages/form.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        return {'sondage': None, 'options': []}

    def post(self, request, *args, **kwargs):
        titre = request.POST.get('titre')
        description = request.POST.get('description')
        options = request.POST.getlist('options')

        if titre:
            sondage = Sondage.objects.create(
                titre=titre,
                description=description,
                auteur=request.user
            )
            for opt in options:
                if opt.strip():
                    Option.objects.create(sondage=sondage, texte=opt.strip())
        return redirect('mes_sondages')


# --- Affichage des sondages de l'utilisateur ---
class MesSondagesView(TemplateView):
    template_name = 'sondages/mes_sondages.html'
    context_object_name = 'sondages' 

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sondages'] = Sondage.objects.filter(auteur=self.request.user)
        #context['sondages'] = Sondage.objects.prefetch_related('option_set').all()

        return context
    
    def get_queryset(self):
        return Sondage.objects.filter(auteur=self.request.user).prefetch_related('options')



# --- Modification d'un sondage existant ---
class SondageUpdateView(TemplateView):
    template_name = 'sondages/form.html'

    def get_context_data(self, **kwargs):
        sondage = get_object_or_404(Sondage, pk=kwargs['pk'])
        return {
            'sondage': sondage,
            'options': sondage.options.all()
        }

    def post(self, request, *args, **kwargs):
        sondage = get_object_or_404(Sondage, pk=kwargs['pk'])
        sondage.titre = request.POST.get('titre')
        sondage.description = request.POST.get('description')
        sondage.save()

        # On supprime toutes les anciennes options
        sondage.options.all().delete()

        # On ajoute les nouvelles options
        options = request.POST.getlist('options')
        for opt in options:
            if opt.strip():
                Option.objects.create(sondage=sondage, texte=opt.strip())

        return redirect('sondage_list')


# --- Suppression d’un sondage ---
class SondageDeleteView(TemplateView):
    template_name = 'sondages/confirm_delete.html'

    def get_context_data(self, **kwargs):
        sondage = get_object_or_404(Sondage, pk=kwargs['pk'])
        return {'sondage': sondage}

    def post(self, request, *args, **kwargs):
        sondage = get_object_or_404(Sondage, pk=kwargs['pk'])
        sondage.delete()
        return redirect('sondage_list')


class TousLesSondagesView(TemplateView):
    template_name = 'sondages/list.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Si l'utilisateur est connecté, on exclut ses propres sondages
        if self.request.user.is_authenticated:
            context['sondages'] = Sondage.objects.exclude(auteur=self.request.user)
        else:
            # Si l'utilisateur n'est pas connecté, on affiche tous les sondages
            context['sondages'] = Sondage.objects.all()
        return context


class VoteView(TemplateView):
    template_name = 'sondages/vote.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        sondage = get_object_or_404(Sondage, pk=kwargs['pk'])
        context['sondage'] = sondage
        return context
    
    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
            
        option_id = request.POST.get('option')
        if option_id:
            option = get_object_or_404(Option, pk=option_id)
            option.votes += 1
            option.save()
            return redirect('sondage_result', pk=option.sondage.pk)
        return redirect('sondage_vote', pk=kwargs['pk'])


class ResultView(TemplateView):
    template_name = 'sondages/result.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        sondage = get_object_or_404(Sondage, pk=kwargs['pk'])
        options = sondage.options.all()
        total_votes = sum(option.votes for option in options)

        options_data = []
        for option in options:
            percent = (option.votes / total_votes * 100) if total_votes > 0 else 0
            options_data.append({
                'texte': option.texte,
                'votes': option.votes,
                'percent': round(percent, 2)
            })

        context.update({
            'sondage': sondage,
            'total_votes': total_votes,
            'options_data': options_data
        })
        return context
