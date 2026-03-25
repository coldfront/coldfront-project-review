from coldfront.forms.mixins import (
    HorizontalFormMixin,
)
from coldfront.ras.models import Project
from coldfront.users.models import User
from crispy_forms.layout import Layout
from django import forms
from django.utils.translation import gettext_lazy as _


class ProjectReviewForm(HorizontalFormMixin, forms.ModelForm):
    owner = forms.ModelChoiceField(
        queryset=User.objects.all(),
        label=_("Owner"),
        required=False,
        disabled=True,
    )

    class Meta:
        model = Project
        fields = [
            "name",
            "description",
            "owner",
        ]

    @property
    def fieldsets(self):
        return [
            Layout(
                "name",
                "description",
                "owner",
            ),
        ]


class ProjectSubmitReviewForm(ProjectReviewForm):
    attestation = forms.BooleanField(
        label=_(
            "By checking this box I acknowledge that I have updated my project to the best of my knowledge"
        ),
        required=True,
    )

    class Meta:
        model = Project
        fields = [
            "name",
            "description",
            "owner",
            "attestation",
        ]

    @property
    def fieldsets(self):
        return [
            Layout(
                "name",
                "description",
                "owner",
                "attestation",
            ),
        ]
