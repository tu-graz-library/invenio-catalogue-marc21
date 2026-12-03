# SPDX-FileCopyrightText: 2024-2026 Graz University of Technology.
# SPDX-License-Identifier: MIT

"""Schema for marc21 catalogue ui records."""

from invenio_records_marc21.resources.serializers.ui.schema import Marc21UISchema


class Marc21CatalogueUISchema(Marc21UISchema):
    """Schema for dumping extra information for the UI."""
