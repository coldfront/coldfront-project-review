# SPDX-FileCopyrightText: (C) DigitalOcean, LLC
#
# SPDX-License-Identifier: Apache-2.0

from coldfront.plugins import PluginConfig

from .version import __version__


class ColdFrontProjectReviewConfig(PluginConfig):
    name = "coldfront_project_review"
    verbose_name = "ColdFront Project Review"
    version = __version__
    description = "Require project reviews in ColdFront"
    author = "Andrew E. Bruno"
    author_email = "aebruno2@buffalo.edu"
    base_url = "project_review"
    min_version = "2.0.0"
    default_settings = {}

    def ready(self):
        from . import views  # noqa F401

        super().ready()


config = ColdFrontProjectReviewConfig
