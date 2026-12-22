"""Client generated from the library surface. Do not edit."""

# ruff: noqa: E501
from __future__ import annotations

import builtins
from collections.abc import Mapping, Sequence
from functools import cache
from importlib.resources import files
from typing import Any, cast

from codapact.runtime import (
    AuthProvider,
    Middleware,
    RuntimeClient,
    Transport,
    load_model,
)
from codapact.runtime.arguments import UNSET, Unset, call_args
from codapact.runtime.arguments import fields as _fields

from . import types as _t

PROTOCOLS: dict[str, Any] = {}
"""Custom protocol handlers (``module:attribute``) this client registers by default."""


@cache
def _model() -> Any:
    return load_model(files(__package__).joinpath("_model.json"))


class _AccountResource:
    """Operations under ``account``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_current_user(self) -> _t.GetCurrentUserResponse:
        """
        The signed-in account

        `user` is null when the session is not signed in (the CLI reports that as an auth error).
        """
        return cast('_t.GetCurrentUserResponse', self._runtime.call('get_current_user', call_args({})))

    def create_login_token(self) -> _t.CreateLoginTokenResponse:
        """
        Create a one-time login token for another device

        Exchanging the token signs another client in as you (`auth login --scheme account --field ...`). Treat it as a password.
        """
        return cast('_t.CreateLoginTokenResponse', self._runtime.call('create_login_token', call_args({})))

    def list_linked_emails(self) -> _t.ListLinkedEmailsResponse:
        """Mailboxes linked for forwarding reservations"""
        return cast('_t.ListLinkedEmailsResponse', self._runtime.call('list_linked_emails', call_args({})))

    def get_notification_settings(self) -> _t.GetNotificationSettingsResponse:
        """Notification settings"""
        return cast('_t.GetNotificationSettingsResponse', self._runtime.call('get_notification_settings', call_args({})))

    def update_notification_settings(self, *, notification_settings: builtins.dict[str, Any]) -> _t.UpdateNotificationSettingsResponse:
        """Change notification settings"""
        return cast('_t.UpdateNotificationSettingsResponse', self._runtime.call('update_notification_settings', call_args({}, {'body': {'notification_settings': notification_settings}}, required=frozenset({'body'}))))

    def is_username_taken(self, *, username: str) -> _t.IsUsernameTakenResponse:
        """Whether a username is taken"""
        return cast('_t.IsUsernameTakenResponse', self._runtime.call('is_username_taken', call_args({'username': username})))

    def get_session_preferences(self) -> _t.GetSessionPreferencesResponse:
        """Units, date, time and currency preferences"""
        return cast('_t.GetSessionPreferencesResponse', self._runtime.call('get_session_preferences', call_args({})))

    def get_global_config(self) -> _t.GetGlobalConfigResponse:
        """Site-wide feature flags"""
        return cast('_t.GetGlobalConfigResponse', self._runtime.call('get_global_config', call_args({})))

class _AssistantResource:
    """Operations under ``assistant``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_chat(self, *, trip_plan_id: int) -> _t.GetAssistantChatResponse:
        """The AI trip assistant's active chat for a trip"""
        return cast('_t.GetAssistantChatResponse', self._runtime.call('get_assistant_chat', call_args({'trip_plan_id': trip_plan_id})))

class _CommentsResource:
    """Operations under ``comments``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list(self, *, key: str) -> _t.ListCommentsResponse:
        """Comments on a trip or guide"""
        return cast('_t.ListCommentsResponse', self._runtime.call('list_comments', call_args({'key': key})))

    def add(self, *, key: str, text: str, parent_id: int | None | Unset = UNSET) -> _t.AddCommentResponse:
        """Comment on a trip or guide"""
        return cast('_t.AddCommentResponse', self._runtime.call('add_comment', call_args({'key': key}, {'body': {'text': text, 'parent_id': parent_id}}, required=frozenset({'body'}))))

    def edit(self, *, comment_id: int, text: str) -> _t.EditCommentResponse:
        """Edit your comment"""
        return cast('_t.EditCommentResponse', self._runtime.call('edit_comment', call_args({'comment_id': comment_id}, {'body': {'text': text}}, required=frozenset({'body'}))))

    def delete(self, *, comment_id: int) -> _t.DeleteCommentResponse:
        """Delete your comment"""
        return cast('_t.DeleteCommentResponse', self._runtime.call('delete_comment', call_args({'comment_id': comment_id})))

    def list_voters(self, *, comment_id: int) -> _t.ListCommentVotersResponse:
        """Who voted on a comment"""
        return cast('_t.ListCommentVotersResponse', self._runtime.call('list_comment_voters', call_args({'comment_id': comment_id})))

class _EditResource:
    """Operations under ``edit``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def apply_ops(self, *, key: str, ops: builtins.list[_t.Json0Op]) -> _t.ApplyOpsResponse:
        """
        Apply json0 operations to a trip document

        The server applies the ops to the latest version of the trip and pushes them to open browser tabs. Paths are positional: run `trips get` right before writing so indexes are current. Examples: rename `[{"p":["title"],"t":"text0","o":[{"p":0,"i":"Day 1 "}]}]`; move a block `[{"p":["itinerary","sections",1,"blocks",3],"lm":0}]`.
        """
        return cast('_t.ApplyOpsResponse', self._runtime.call('apply_ops', call_args({'key': key}, {'body': {'ops': ops}}, required=frozenset({'body'}))))

    def add_places(self, *, key: str, section_id: int, places: builtins.list[_t.AddPlacesBodyPlacesItem], duplicate_place_action: _t.AddPlacesBodyDuplicatePlaceAction | Unset = UNSET) -> _t.AddPlacesResponse:
        """
        Add places to a section

        `place` is the `data` of `places details` for a Google place id; `text` is an optional Quill delta note.
        """
        return cast('_t.AddPlacesResponse', self._runtime.call('add_places', call_args({'key': key, 'section_id': section_id}, {'body': {'places': places, 'duplicate_place_action': duplicate_place_action}}, required=frozenset({'body'}))))

    def remove_places(self, *, key: str, section_id: int, place_ids: builtins.list[str]) -> _t.RemovePlacesResponse:
        """Remove places from a section"""
        return cast('_t.RemovePlacesResponse', self._runtime.call('remove_places', call_args({'key': key, 'section_id': section_id}, {'body': {'place_ids': place_ids}}, required=frozenset({'body'}))))

    def add_checklist_section(self, *, trip_plan_id: int, items: builtins.list[str]) -> _t.AddChecklistSectionResponse:
        """Add a checklist section to a trip"""
        return cast('_t.AddChecklistSectionResponse', self._runtime.call('add_checklist_section', call_args({}, {'body': {'trip_plan_id': trip_plan_id, 'items': items}}, required=frozenset({'body'}))))

    def autofill_day(self, *, trip_plan_id: int, section_date: str, geo_id: int, language: str | Unset = UNSET) -> _t.AutofillDayResponse:
        """Fill a day with suggested places"""
        return cast('_t.AutofillDayResponse', self._runtime.call('autofill_day', call_args({}, {'body': {'trip_plan_id': trip_plan_id, 'section_date': section_date, 'geo_id': geo_id, 'language': language}}, required=frozenset({'body'}))))

class _FlightsResource:
    """Operations under ``flights``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list_airlines(self) -> _t.ListAirlinesResponse:
        """All airlines (IATA/ICAO codes)"""
        return cast('_t.ListAirlinesResponse', self._runtime.call('list_airlines', call_args({})))

    def search_airports(self, *, query: str) -> _t.SearchAirportsResponse:
        """Find airports by code, name or city"""
        return cast('_t.SearchAirportsResponse', self._runtime.call('search_airports', call_args({'query': query})))

class _GeoResource:
    """Operations under ``geo``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def autocomplete(self, *, query: str) -> _t.AutocompleteResponse:
        """Find destinations by name"""
        return cast('_t.AutocompleteResponse', self._runtime.call('autocomplete', call_args({'query': query})))

    def search(self, *, query: str) -> _t.SearchResponse:
        """Find destinations and users (site search)"""
        return cast('_t.SearchResponse', self._runtime.call('search', call_args({'query': query})))

    def get(self, *, geo_id: int) -> _t.GetGeoResponse:
        """A destination's basic record"""
        return cast('_t.GetGeoResponse', self._runtime.call('get_geo', call_args({'geo_id': geo_id})))

    def get_details(self, *, geo_id: int) -> _t.GetGeoDetailsResponse:
        """A destination with client fields"""
        return cast('_t.GetGeoDetailsResponse', self._runtime.call('get_geo_details', call_args({'geo_id': geo_id})))

    def get_explore_page(self, *, geo_id: int) -> _t.GetExplorePageResponse:
        """Explore page: nearby places, lists, categories"""
        return cast('_t.GetExplorePageResponse', self._runtime.call('get_explore_page', call_args({'geo_id': geo_id})))

    def get_trip_planner_page(self, *, geo_id: int) -> _t.GetTripPlannerPageResponse:
        """Top places for planning a trip to a destination"""
        return cast('_t.GetTripPlannerPageResponse', self._runtime.call('get_trip_planner_page', call_args({'geo_id': geo_id})))

    def list_itineraries(self, *, geo_id: int) -> _t.ListItinerariesResponse:
        """Sample itineraries for a destination"""
        return cast('_t.ListItinerariesResponse', self._runtime.call('list_itineraries', call_args({'geo_id': geo_id})))

    def list_countries(self) -> _t.ListCountriesResponse:
        """All countries"""
        return cast('_t.ListCountriesResponse', self._runtime.call('list_countries', call_args({})))

    def list_with_guides(self) -> _t.ListWithGuidesResponse:
        """Destinations that have good guides"""
        return cast('_t.ListWithGuidesResponse', self._runtime.call('list_with_guides', call_args({})))

    def find_country_for_ip(self) -> _t.FindCountryForIpResponse:
        """The country of your IP address"""
        return cast('_t.FindCountryForIpResponse', self._runtime.call('find_country_for_ip', call_args({})))

class _GuidesResource:
    """Operations under ``guides``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def browse(self) -> _t.BrowseGuidesResponse:
        """Popular guides and guide counts by destination"""
        return cast('_t.BrowseGuidesResponse', self._runtime.call('browse_guides', call_args({})))

    def list_for_destination(self, *, geo_id: int) -> _t.ListGuidesForDestinationResponse:
        """Guides for a destination and nearby ones"""
        return cast('_t.ListGuidesForDestinationResponse', self._runtime.call('list_guides_for_destination', call_args({'geo_id': geo_id})))

    def featured(self) -> _t.FeaturedResponse:
        """Featured guides"""
        return cast('_t.FeaturedResponse', self._runtime.call('featured', call_args({})))

class _NotificationsResource:
    """Operations under ``notifications``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list(self, *, offset: int | Unset = UNSET) -> _t.ListNotificationsResponse:
        """Your notifications, newest first"""
        return cast('_t.ListNotificationsResponse', self._runtime.call('list_notifications', call_args({'offset': offset})))

    def mark_read(self, *, notification_ids: builtins.list[int]) -> _t.MarkNotificationsReadResponse:
        """Mark notifications read"""
        return cast('_t.MarkNotificationsReadResponse', self._runtime.call('mark_notifications_read', call_args({}, {'body': {'notification_ids': notification_ids}}, required=frozenset({'body'}))))

class _PlacesResource:
    """Operations under ``places``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def autocomplete(self, *, request: builtins.dict[str, Any]) -> _t.AutocompletePlacesResponse:
        """
        Search places by name near a point

        Results carry `place_id`; get the full record with `places details`. `location` and `radius` are required.
        """
        return cast('_t.AutocompletePlacesResponse', self._runtime.call('autocomplete_places', call_args({'request': request})))

    def get_details(self, *, place_id: str, language: str | Unset = UNSET) -> _t.GetPlaceDetailsResponse:
        """Google place details by place id"""
        return cast('_t.GetPlaceDetailsResponse', self._runtime.call('get_place_details', call_args({'place_id': place_id, 'language': language})))

    def get_card(self, *, place_id: str, language: str | Unset = UNSET) -> _t.GetPlaceCardResponse:
        """Place details plus Wanderlog's card data"""
        return cast('_t.GetPlaceCardResponse', self._runtime.call('get_place_card', call_args({'place_id': place_id, 'language': language})))

    def get_metadata(self, *, place_ids: str, list_id: str | Unset = UNSET, list_type: str | Unset = UNSET, ensure_place_details_are_fresh: bool | Unset = UNSET, include_needs_booking: bool | Unset = UNSET) -> _t.GetPlacesMetadataResponse:
        """Wanderlog metadata for places in a list"""
        return cast('_t.GetPlacesMetadataResponse', self._runtime.call('get_places_metadata', call_args({'place_ids': place_ids, 'list_id': list_id, 'list_type': list_type, 'ensure_place_details_are_fresh': ensure_place_details_are_fresh, 'include_needs_booking': include_needs_booking})))

    def get(self, *, place_id: int) -> _t.GetPlaceResponse:
        """A Wanderlog place page: reviews summary, tips, booking"""
        return cast('_t.GetPlaceResponse', self._runtime.call('get_place', call_args({'place_id': place_id})))

    def get_snippets(self, *, place_id: int) -> _t.GetPlaceSnippetsResponse:
        """Web snippets about a place"""
        return cast('_t.GetPlaceSnippetsResponse', self._runtime.call('get_place_snippets', call_args({'place_id': place_id})))

    def get_photos(self, *, place_id: str, place: _t.PlaceDetails) -> _t.GetPlacePhotosResponse:
        """Photo URLs for a place"""
        return cast('_t.GetPlacePhotosResponse', self._runtime.call('get_place_photos', call_args({'place_id': place_id}, {'body': {'place': place}}, required=frozenset({'body'}))))

    def recommend(self, *, trip_plan_id: int, geo_id: int, input: _t.RecommendPlacesBodyInputOption1 | None | Unset = UNSET, excluding_place_ids: builtins.list[str] | Unset = UNSET) -> _t.RecommendPlacesResponse:
        """Suggested places for a trip"""
        return cast('_t.RecommendPlacesResponse', self._runtime.call('recommend_places', call_args({}, {'body': {'trip_plan_id': trip_plan_id, 'geo_id': geo_id, 'input': input, 'excluding_place_ids': excluding_place_ids}}, required=frozenset({'body'}))))

class _ProfilesResource:
    """Operations under ``profiles``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_my(self) -> _t.GetMyProfileResponse:
        """
        Your profile, your trips and guides, and the trash

        `deleted` lists trips in the trash (restore with `trash restore`).
        """
        return cast('_t.GetMyProfileResponse', self._runtime.call('get_my_profile', call_args({})))

    def get(self, *, username: str) -> _t.GetProfileResponse:
        """A user's public profile and trips"""
        return cast('_t.GetProfileResponse', self._runtime.call('get_profile', call_args({'username': username})))

class _SharingResource:
    """Operations under ``sharing``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list_invites(self, *, key: str) -> _t.ListInvitesResponse:
        """Pending invitations to a trip"""
        return cast('_t.ListInvitesResponse', self._runtime.call('list_invites', call_args({'key': key})))

    def invite(self, *, key: str, invitees: builtins.list[builtins.dict[str, Any]], message: str | None | Unset = UNSET) -> _t.InviteResponse:
        """
        Invite people to edit a trip

        Sends invitation emails.
        """
        return cast('_t.InviteResponse', self._runtime.call('invite', call_args({'key': key}, {'body': {'invitees': invitees, 'message': message}}, required=frozenset({'body'}))))

    def add_collaborator(self, *, key: str, user_id: int) -> _t.AddCollaboratorResponse:
        """Add a collaborator by user id"""
        return cast('_t.AddCollaboratorResponse', self._runtime.call('add_collaborator', call_args({'key': key}, {'body': {'user_id': user_id}}, required=frozenset({'body'}))))

    def remove_collaborator(self, *, key: str, user_id: int) -> _t.RemoveCollaboratorResponse:
        """Remove a collaborator"""
        return cast('_t.RemoveCollaboratorResponse', self._runtime.call('remove_collaborator', call_args({'key': key}, {'body': {'user_id': user_id}}, required=frozenset({'body'}))))

    def create_share_key(self, *, key: str, permissions: str) -> _t.CreateShareKeyResponse:
        """Create a share link key"""
        return cast('_t.CreateShareKeyResponse', self._runtime.call('create_share_key', call_args({'key': key}, {'body': {'permissions': permissions}}, required=frozenset({'body'}))))

class _SubscriptionResource:
    """Operations under ``subscription``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get_info(self) -> _t.GetSubscriptionInfoResponse:
        """Wanderlog Pro plans and your subscription"""
        return cast('_t.GetSubscriptionInfoResponse', self._runtime.call('get_subscription_info', call_args({})))

    def get_discount_info(self) -> _t.GetDiscountInfoResponse:
        """Current Pro discount"""
        return cast('_t.GetDiscountInfoResponse', self._runtime.call('get_discount_info', call_args({})))

    def get_latest_price(self) -> _t.GetLatestSubscriptionPriceResponse:
        """Current Pro price"""
        return cast('_t.GetLatestSubscriptionPriceResponse', self._runtime.call('get_latest_subscription_price', call_args({})))

class _TrashResource:
    """Operations under ``trash``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def restore(self, *, keys: builtins.list[str]) -> _t.RestoreResponse:
        """
        Restore trips from the trash

        Trips in the trash are listed under `deleted` in `profiles get-my`.
        """
        return cast('_t.RestoreResponse', self._runtime.call('restore', call_args({}, {'body': {'keys': keys}}, required=frozenset({'body'}))))

    def purge(self, *, keys: builtins.list[str]) -> _t.PurgeResponse:
        """
        Permanently delete trips from the trash

        Cannot be undone.
        """
        return cast('_t.PurgeResponse', self._runtime.call('purge', call_args({}, {'body': {'keys': keys}}, required=frozenset({'body'}))))

class _TripsResource:
    """Operations under ``trips``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list(self) -> _t.ListTripsResponse:
        """Your trips (plans and guides you own or edit)"""
        return cast('_t.ListTripsResponse', self._runtime.call('list_trips', call_args({})))

    def create(self, *, geo_ids: builtins.list[int], type_: _t.CreateTripBodyType | Unset = UNSET, title: str | None | Unset = UNSET, start_date: str | None | Unset = UNSET, end_date: str | None | Unset = UNSET, privacy: _t.CreateTripBodyPrivacy | Unset = UNSET, is_map_embed: bool | Unset = UNSET, initial_maps_place_ids: builtins.list[str] | Unset = UNSET, initial_sections: builtins.list[builtins.dict[str, Any]] | None | Unset = UNSET, initial_email_id: int | None | Unset = UNSET, autogenerate_itinerary_options: builtins.dict[str, Any] | None | Unset = UNSET, language: str | Unset = UNSET) -> _t.CreateTripResponse:
        """Create a trip plan"""
        return cast('_t.CreateTripResponse', self._runtime.call('create_trip', call_args({}, {'body': {'geo_ids': geo_ids, 'type': type_, 'title': title, 'start_date': start_date, 'end_date': end_date, 'privacy': privacy, 'is_map_embed': is_map_embed, 'initial_maps_place_ids': initial_maps_place_ids, 'initial_sections': initial_sections, 'initial_email_id': initial_email_id, 'autogenerate_itinerary_options': autogenerate_itinerary_options, 'language': language}}, required=frozenset({'body'}))))

    def get_home(self) -> _t.GetHomeResponse:
        """Home page: your trips, shared trips, guides"""
        return cast('_t.GetHomeResponse', self._runtime.call('get_home', call_args({})))

    def list_recently_viewed(self, *, offset: int | Unset = UNSET) -> _t.ListRecentlyViewedResponse:
        """Trips and guides you viewed recently"""
        return cast('_t.ListRecentlyViewedResponse', self._runtime.call('list_recently_viewed', call_args({'offset': offset})))

    def get_feed(self) -> _t.GetFeedResponse:
        """Activity feed (friends' trips, upcoming trip)"""
        return cast('_t.GetFeedResponse', self._runtime.call('get_feed', call_args({})))

    def get_most_recently_edited(self) -> _t.GetMostRecentlyEditedResponse:
        """The trip you edited last"""
        return cast('_t.GetMostRecentlyEditedResponse', self._runtime.call('get_most_recently_edited', call_args({})))

    def list_friends(self) -> _t.ListFriendsTripsResponse:
        """Trips by people you follow"""
        return cast('_t.ListFriendsTripsResponse', self._runtime.call('list_friends_trips', call_args({})))

    def get(self, *, key: str, client_schema_version: int | Unset = UNSET, register_view: bool | Unset = UNSET) -> _t.GetTripResponse:
        """
        A whole trip: itinerary, places, budget, checklists

        Works without signing in when you have the key: a trip key grants access by itself.
        """
        return cast('_t.GetTripResponse', self._runtime.call('get_trip', call_args({'key': key, 'client_schema_version': client_schema_version, 'register_view': register_view})))

    def delete(self, *, key: str) -> _t.DeleteTripResponse:
        """
        Move a trip to the trash

        Recoverable with `trash restore` until purged.
        """
        return cast('_t.DeleteTripResponse', self._runtime.call('delete_trip', call_args({'key': key})))

    def list_places(self, *, key: str) -> _t.ListTripPlacesResponse:
        """Places in a trip, by section, with metadata"""
        return cast('_t.ListTripPlacesResponse', self._runtime.call('list_trip_places', call_args({'key': key})))

    def list_sections(self, *, key: str) -> _t.ListTripSectionsResponse:
        """Section ids and headings (targets for adding places)"""
        return cast('_t.ListTripSectionsResponse', self._runtime.call('list_trip_sections', call_args({'key': key})))

    def list_images(self, *, key: str) -> _t.ListTripImagesResponse:
        """Images attached to a trip"""
        return cast('_t.ListTripImagesResponse', self._runtime.call('list_trip_images', call_args({'key': key})))

    def list_forwarded_emails(self, *, key: str) -> _t.ListForwardedEmailsResponse:
        """Reservation emails forwarded to the trip"""
        return cast('_t.ListForwardedEmailsResponse', self._runtime.call('list_forwarded_emails', call_args({'key': key})))

    def export_expenses(self, *, key: str) -> str:
        """
        Budget expenses as CSV

        Columns: ID, Date, Expense, Amount, Currency, Category, Paid by, then one column per traveller.
        """
        return cast('str', self._runtime.call('export_expenses', call_args({'key': key})))

    def is_update_required(self, *, key: str, client_schema_version: int | Unset = UNSET) -> _t.IsUpdateRequiredResponse:
        """Whether a client schema is too old for the trip"""
        return cast('_t.IsUpdateRequiredResponse', self._runtime.call('is_update_required', call_args({'key': key, 'client_schema_version': client_schema_version})))

    def get_distinction(self, *, key: str) -> _t.GetDistinctionResponse:
        """A guide's badge"""
        return cast('_t.GetDistinctionResponse', self._runtime.call('get_distinction', call_args({'key': key})))

    def update_view_settings(self, *, key: str, web_collapsed_sections: builtins.dict[str, Any] | Unset = UNSET, mobile_collapsed_sections: builtins.dict[str, Any] | Unset = UNSET, last_currency_code: str | Unset = UNSET) -> _t.UpdateTripViewSettingsResponse:
        """Your view settings for a trip (collapsed sections, currency)"""
        return cast('_t.UpdateTripViewSettingsResponse', self._runtime.call('update_trip_view_settings', call_args({'key': key}, {'body': {'settings': _fields({'web_collapsed_sections': web_collapsed_sections, 'mobile_collapsed_sections': mobile_collapsed_sections, 'last_currency_code': last_currency_code})}})))

    def register_view(self, *, key: str) -> _t.RegisterViewResponse:
        """Record a view of a trip or guide"""
        return cast('_t.RegisterViewResponse', self._runtime.call('register_view', call_args({'key': key})))

    def like(self, *, key: str, liked: bool) -> _t.LikeTripResponse:
        """Like or unlike a guide"""
        return cast('_t.LikeTripResponse', self._runtime.call('like_trip', call_args({'key': key}, {'body': {'liked': liked}}, required=frozenset({'body'}))))

    def get_likes(self, *, keys: builtins.list[str]) -> _t.GetLikesResponse:
        """Your like state for several trips"""
        return cast('_t.GetLikesResponse', self._runtime.call('get_likes', call_args({}, {'body': {'keys': keys}}, required=frozenset({'body'}))))

    def create_guide_from(self, *, key: str) -> _t.CreateGuideFromTripResponse:
        """Copy a trip into a new guide"""
        return cast('_t.CreateGuideFromTripResponse', self._runtime.call('create_guide_from_trip', call_args({'key': key})))

    def set_destination(self, *, key: str, geo_id: int) -> _t.SetTripDestinationResponse:
        """Change a trip's main destination"""
        return cast('_t.SetTripDestinationResponse', self._runtime.call('set_trip_destination', call_args({'key': key, 'geo_id': geo_id})))

    def get_journal(self, *, journal_key: str) -> _t.GetJournalResponse:
        """A trip's travel journal (read-only view)"""
        return cast('_t.GetJournalResponse', self._runtime.call('get_journal', call_args({'journal_key': journal_key})))

class _UsersResource:
    """Operations under ``users``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def search(self, *, query: str) -> _t.SearchUsersResponse:
        """Find users by name or username"""
        return cast('_t.SearchUsersResponse', self._runtime.call('search_users', call_args({'query': query})))

    def get_leaderboard(self) -> _t.GetLeaderboardResponse:
        """Most-travelled users"""
        return cast('_t.GetLeaderboardResponse', self._runtime.call('get_leaderboard', call_args({})))

    def list_follows(self, *, user_id: int) -> _t.ListFollowsResponse:
        """Who a user follows and is followed by"""
        return cast('_t.ListFollowsResponse', self._runtime.call('list_follows', call_args({'user_id': user_id})))

    def get_following_state(self, *, user_ids: builtins.list[int]) -> _t.GetFollowingStateResponse:
        """Whether you follow each of these users"""
        return cast('_t.GetFollowingStateResponse', self._runtime.call('get_following_state', call_args({}, {'body': {'user_ids': user_ids}}, required=frozenset({'body'}))))

    def list_followed_who_visited(self, *, geo_id: int) -> _t.ListFollowedWhoVisitedResponse:
        """People you follow who visited a destination"""
        return cast('_t.ListFollowedWhoVisitedResponse', self._runtime.call('list_followed_who_visited', call_args({'geo_id': geo_id})))

    def set_following(self, *, user_ids_to_follow: builtins.list[int], following: bool) -> _t.SetFollowingResponse:
        """Follow or unfollow users"""
        return cast('_t.SetFollowingResponse', self._runtime.call('set_following', call_args({}, {'body': {'user_ids_to_follow': user_ids_to_follow, 'following': following}}, required=frozenset({'body'}))))


class Client:
    """
    Wanderlog client.

    Default base URL: https://wanderlog.com
    """

    def __init__(
        self,
        *,
        base_url: str | None = None,
        auth: AuthProvider | None = None,
        transport: Transport | None = None,
        middleware: Sequence[Middleware] | None = None,
        validate: bool = True,
        timeout: float = 30.0,
        allow_private: bool = False,
        response_validation: str = "strict",
        proxy: str | None = None,
        protocols: Mapping[str, Any] | None = None,
        hooks: Sequence[Any] = (),
        insecure: bool = False,
        server_fingerprints: Mapping[str, str] | None = None,
    ) -> None:
        self._runtime = RuntimeClient(
            _model(),
            base_url=base_url,
            auth=auth,
            transport=transport,
            middleware=middleware,
            validate=validate,
            timeout=timeout,
            allow_private=allow_private,
            response_validation=response_validation,
            proxy=proxy,
            protocols={**PROTOCOLS, **(protocols or {})},
            hooks=hooks,
            insecure=insecure,
            server_fingerprints=server_fingerprints,
        )
        self.account = _AccountResource(self._runtime)
        self.assistant = _AssistantResource(self._runtime)
        self.comments = _CommentsResource(self._runtime)
        self.edit = _EditResource(self._runtime)
        self.flights = _FlightsResource(self._runtime)
        self.geo = _GeoResource(self._runtime)
        self.guides = _GuidesResource(self._runtime)
        self.notifications = _NotificationsResource(self._runtime)
        self.places = _PlacesResource(self._runtime)
        self.profiles = _ProfilesResource(self._runtime)
        self.sharing = _SharingResource(self._runtime)
        self.subscription = _SubscriptionResource(self._runtime)
        self.trash = _TrashResource(self._runtime)
        self.trips = _TripsResource(self._runtime)
        self.users = _UsersResource(self._runtime)
