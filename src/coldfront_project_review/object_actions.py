# SPDX-FileCopyrightText: (C) ColdFront Authors
#
# SPDX-License-Identifier: Apache-2.0

from coldfront.views.object_actions import ObjectAction
from django.utils.translation import gettext_lazy as _


class ReviewObject(ObjectAction):
    """
    Perform a Review transition on an object.
    """

    name = "review"
    label = _("Review")
    multi = False
    transition = "review"
    url_kwargs = ["pk"]
    permissions_required = {"review"}
    template_name = "button.review"
