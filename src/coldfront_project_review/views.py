# SPDX-FileCopyrightText: (C) DigitalOcean, LLC
#
# SPDX-License-Identifier: Apache-2.0

from coldfront.ras import object_actions as actions
from coldfront.ras.choices import ProjectStatusChoices
from coldfront.ras.models import Project
from coldfront.registry import register_model_view
from coldfront.views import ViewTab, generic
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _

from .flows import ProjectStatusFlow
from .forms import ProjectReviewForm, ProjectSubmitReviewForm


class BaseProjectReviewFlowView(generic.ObjectFlowView):
    queryset = Project.objects.all()
    form = ProjectReviewForm
    flow = ProjectStatusFlow


@register_model_view(Project, "approve")
class ProjectApproveView(BaseProjectReviewFlowView):
    action = actions.ApproveObject


@register_model_view(Project, "deny")
class ProjectDenyView(BaseProjectReviewFlowView):
    action = actions.DenyObject


@register_model_view(Project, "review")
class ProjectReviewView(BaseProjectReviewFlowView):
    action = actions.ReviewObject
    form = ProjectSubmitReviewForm


@register_model_view(Project, "reviewrequired", path="review-required")
class ProjectReviewRequiredView(generic.ObjectView):
    queryset = Project.objects.all()
    template_name = "project_review/review.html"
    tab = ViewTab(
        label=_("Review"),
        badge=lambda obj: (
            format_html('<i class="fa-solid fa-check"></i>')
            if obj.status == ProjectStatusChoices.STATUS_ACTIVE
            else format_html('<i class="fa-solid fa-warning"></i>')
        ),
        permission="ras.change_project",
        weight=200,
    )

    def get_extra_context(self, request, instance):
        # Get the outgoing transitions for the current status so we can display the appropriate buttons
        actions = ProjectStatusFlow.get_actions(
            ProjectStatusFlow.get_outgoing_transitions(instance)
        )
        transitions = (
            self.get_permitted_actions(request.user, model=Project, actions=actions)
            if actions
            else None
        )
        return {
            "transitions": transitions,
        }
