# Copyright 2025 Google LLC All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""WRITE tools for the Google Analytics Admin API (local fork).

These are NOT in the upstream read-only server. Creating a custom dimension or a
key event is a permanent property-config change, so it requires:
  1. The `analytics.edit` OAuth scope (added in tools/client.py), AND
  2. The authenticated principal (the service account) to hold an
     Editor / Administrator role on the GA4 property.
Without (2) the API returns PERMISSION_DENIED.
"""

import asyncio
from typing import Any, Dict, Optional

from google.analytics import admin_v1beta

from analytics_mcp.tools.client import create_admin_api_client
from analytics_mcp.tools.utils import construct_property_rn, proto_to_dict


def _dimension_scope(scope: str) -> "admin_v1beta.CustomDimension.DimensionScope":
    """Maps a scope string to the CustomDimension.DimensionScope enum."""
    name = (scope or "EVENT").strip().upper()
    enum_cls = admin_v1beta.CustomDimension.DimensionScope
    if hasattr(enum_cls, name) and name != "DIMENSION_SCOPE_UNSPECIFIED":
        return getattr(enum_cls, name)
    raise ValueError(
        f"Invalid custom-dimension scope '{scope}'. Use one of: EVENT, USER, ITEM."
    )


def _counting_method(method: str) -> "admin_v1beta.KeyEvent.CountingMethod":
    """Maps a counting-method string to the KeyEvent.CountingMethod enum."""
    name = (method or "ONCE_PER_EVENT").strip().upper()
    enum_cls = admin_v1beta.KeyEvent.CountingMethod
    if hasattr(enum_cls, name) and name != "COUNTING_METHOD_UNSPECIFIED":
        return getattr(enum_cls, name)
    raise ValueError(
        f"Invalid counting_method '{method}'. Use ONCE_PER_EVENT or ONCE_PER_SESSION."
    )


async def create_custom_dimension(
    property_id: int | str,
    parameter_name: str,
    display_name: str,
    description: Optional[str] = None,
    scope: str = "EVENT",
    disallow_ads_personalization: bool = False,
) -> Dict[str, Any]:
    """Creates a custom dimension on a GA4 property (WRITE).

    Permanently registers an event/user/item parameter so it is reportable in GA4.
    Requires the analytics.edit scope and an Editor/Administrator role on the property.

    Args:
        property_id: The GA4 property ID. Accepts a number or 'properties/<number>'.
        parameter_name: The dataLayer/event parameter key to register, e.g.
          'fs_respin_genre'. Event-scoped: 1-40 chars; user-scoped: 1-24 chars.
        display_name: Human-readable name shown in the GA4 UI (<= 82 chars).
        description: Optional description (<= 150 chars).
        scope: 'EVENT' (default), 'USER', or 'ITEM'.
        disallow_ads_personalization: If True, marks as NPA (user-scoped only).
    """
    dimension = admin_v1beta.CustomDimension(
        parameter_name=parameter_name,
        display_name=display_name,
        description=description or "",
        scope=_dimension_scope(scope),
        disallow_ads_personalization=disallow_ads_personalization,
    )
    request = admin_v1beta.CreateCustomDimensionRequest(
        parent=construct_property_rn(property_id),
        custom_dimension=dimension,
    )

    def _sync_call():
        return proto_to_dict(
            create_admin_api_client().create_custom_dimension(request=request)
        )

    return await asyncio.to_thread(_sync_call)


async def create_key_event(
    property_id: int | str,
    event_name: str,
    counting_method: str = "ONCE_PER_EVENT",
) -> Dict[str, Any]:
    """Marks an event as a Key Event / conversion on a GA4 property (WRITE).

    Requires the analytics.edit scope and an Editor/Administrator role on the property.

    Args:
        property_id: The GA4 property ID. Accepts a number or 'properties/<number>'.
        event_name: The event name to mark as a key event, e.g. 'fs_respin_start'.
        counting_method: 'ONCE_PER_EVENT' (default) or 'ONCE_PER_SESSION'.
    """
    key_event = admin_v1beta.KeyEvent(
        event_name=event_name,
        counting_method=_counting_method(counting_method),
    )
    request = admin_v1beta.CreateKeyEventRequest(
        parent=construct_property_rn(property_id),
        key_event=key_event,
    )

    def _sync_call():
        return proto_to_dict(
            create_admin_api_client().create_key_event(request=request)
        )

    return await asyncio.to_thread(_sync_call)
