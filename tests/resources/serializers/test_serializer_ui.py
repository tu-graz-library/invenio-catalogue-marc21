# SPDX-FileCopyrightText: 2026 Graz University of Technology.
# SPDX-License-Identifier: MIT

"""Tests for Resources UI catalogue serializer."""

from collections.abc import Callable
from json import load
from pathlib import Path
from typing import Any

import decorator
import pytest
from flask import Flask

from invenio_catalogue_marc21.resources.serializers.ui import (
    Marc21CatalogueUIJSONSerializer,
)


def load_as_json(func: Callable) -> Any:  # noqa: ANN401
    """Decorate to load content of file as dictionary from a json file."""

    def wrapper(*args: dict, **__: dict) -> Any:  # noqa: ANN401
        parent = Path(__file__).parent
        with Path(f"{parent}/data/{args[2]}.json").open() as fp:
            test = load(fp)
        with Path(f"{parent}/data/{args[3]}.json").open() as fp:
            expected = load(fp)
        return func(args[1], test, expected)

    return decorator.decorator(wrapper, func)


@pytest.mark.parametrize(
    ("test_record", "expected_ui"),
    [
        ("publ_ebook_test", "publ_ebook_expected_ui"),
    ],
)
@load_as_json
def test_ui_json_serializer_dump_obj(
    app: Flask,
    test_record: dict,
    expected_ui: dict,
) -> None:
    """Test ui json serializer."""
    with app.app_context():
        cat = Marc21CatalogueUIJSONSerializer()
        obj = cat.dump_obj(test_record)

        assert isinstance(obj["metadata"], dict)
        assert expected_ui["ui"]["metadata"] == obj["ui"]["metadata"]
