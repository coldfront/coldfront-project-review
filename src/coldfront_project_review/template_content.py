# SPDX-FileCopyrightText: (C) DigitalOcean, LLC
#
# SPDX-License-Identifier: Apache-2.0

from coldfront.plugins.templates import PluginTemplateExtension


class ProjectContent(PluginTemplateExtension):
    models = ["ras.project"]

    def alerts(self):
        return self.render("project_review/alert.html")


template_extensions = [ProjectContent]
