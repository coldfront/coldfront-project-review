# SPDX-FileCopyrightText: (C) ColdFront Authors
#
# SPDX-License-Identifier: Apache-2.0

from coldfront.flows import ColdFrontFlow
from coldfront.ras import object_actions as actions
from coldfront.ras.choices import ProjectStatusChoices
from coldfront.ras.flows import AllocationStatusFlow
from django.db import transaction
from django.utils.translation import gettext_lazy as _
from viewflow import fsm

from .object_actions import ReviewObject


class AllocationStatusWithProjectReviewFlow(AllocationStatusFlow):
    """
    Custom allocation status workflow that requires a project review before an allocation can be requested
    """

    def can_request(self, user):
        """
        Checks to see if the project has been reviewed before an allocation can be requested.
        """
        return self.allocation.project.status == ProjectStatusChoices.STATUS_ACTIVE


class ProjectStatusFlow(ColdFrontFlow):
    """
    Project reivew status workflow defines the transitions between the statuses of a Project.
    """

    status = fsm.State(ProjectStatusChoices, default=ProjectStatusChoices.STATUS_ACTIVE)
    label = "Project"
    actions = (
        actions.ApproveObject,
        actions.DenyObject,
        ReviewObject,
    )

    def __init__(self, project):
        self.project = project

    @status.setter()
    def _set_project_status(self, value):
        self.project.status = value

    @status.getter()
    def _get_project_status(self):
        return self.project.status

    @status.on_success()
    def _on_success_transition(self, descriptor, source, target):
        if self.project is None:
            return

        with transaction.atomic():
            self.project.save()

    @status.transition(
        source={
            "pending",
        },
        target="reviewed",
        label=_("Review"),
    )
    def review(self):
        pass

    @status.transition(
        source={
            "reviewed",
        },
        target=ProjectStatusChoices.STATUS_ACTIVE,
        label=_("Approve"),
    )
    def approve(self):
        pass

    @status.transition(
        source={
            "reviewed",
        },
        target="denied",
        label=_("Deny"),
    )
    def deny(self):
        pass

    @classmethod
    def get_outgoing_transitions(cls, instance):
        if not instance.status:
            return []

        return [t.slug for t in cls.status.get_outgoing_transitions(instance.status)]
