"""Types generated from the semantic model. Do not edit."""

# ruff: noqa: E501, UP013
from __future__ import annotations

from typing import (
    Any,
    Literal,
    NotRequired,
    TypedDict,
)

__all__ = ['AddChecklistSectionBody', 'AddChecklistSectionResponse', 'AddCollaboratorBody', 'AddCollaboratorResponse', 'AddCommentBody', 'AddCommentResponse', 'AddPlacesBody', 'AddPlacesBodyDuplicatePlaceAction', 'AddPlacesBodyPlacesItem', 'AddPlacesResponse', 'Airline', 'Airport', 'ApplyOpsBody', 'ApplyOpsResponse', 'AutocompletePlacesResponse', 'AutocompleteResponse', 'AutofillDayBody', 'AutofillDayResponse', 'BrowseGuidesResponse', 'CreateGuideFromTripResponse', 'CreateLoginTokenResponse', 'CreateShareKeyBody', 'CreateShareKeyResponse', 'CreateTripBody', 'CreateTripBodyPrivacy', 'CreateTripBodyType', 'CreateTripResponse', 'CreateTripResponseData', 'DeleteCommentResponse', 'DeleteTripResponse', 'EditCommentBody', 'EditCommentResponse', 'Failure', 'FeaturedResponse', 'FindCountryForIpResponse', 'Geo', 'GetAssistantChatResponse', 'GetCurrentUserResponse', 'GetDiscountInfoResponse', 'GetDistinctionResponse', 'GetExplorePageResponse', 'GetFeedResponse', 'GetFollowingStateBody', 'GetFollowingStateResponse', 'GetGeoDetailsResponse', 'GetGeoResponse', 'GetGlobalConfigResponse', 'GetHomeResponse', 'GetJournalResponse', 'GetLatestSubscriptionPriceResponse', 'GetLeaderboardResponse', 'GetLikesBody', 'GetLikesResponse', 'GetMostRecentlyEditedResponse', 'GetMyProfileResponse', 'GetNotificationSettingsResponse', 'GetPlaceCardResponse', 'GetPlaceDetailsResponse', 'GetPlacePhotosBody', 'GetPlacePhotosResponse', 'GetPlaceResponse', 'GetPlaceSnippetsResponse', 'GetPlacesMetadataResponse', 'GetProfileResponse', 'GetSessionPreferencesResponse', 'GetSubscriptionInfoResponse', 'GetTripPlannerPageResponse', 'GetTripResponse', 'InviteBody', 'InviteResponse', 'IsUpdateRequiredResponse', 'IsUsernameTakenResponse', 'Itinerary', 'Json0Op', 'Json0OpPItem', 'LikeTripBody', 'LikeTripResponse', 'ListAirlinesResponse', 'ListCommentVotersResponse', 'ListCommentsResponse', 'ListCountriesResponse', 'ListCountriesResponseDataItem', 'ListFollowedWhoVisitedResponse', 'ListFollowsResponse', 'ListForwardedEmailsResponse', 'ListFriendsTripsResponse', 'ListGuidesForDestinationResponse', 'ListInvitesResponse', 'ListItinerariesResponse', 'ListLinkedEmailsResponse', 'ListNotificationsResponse', 'ListRecentlyViewedResponse', 'ListTripImagesResponse', 'ListTripPlacesResponse', 'ListTripPlacesResponseData', 'ListTripSectionsResponse', 'ListTripSectionsResponseDataItem', 'ListTripsResponse', 'ListWithGuidesResponse', 'MarkNotificationsReadBody', 'MarkNotificationsReadResponse', 'Notification', 'Ok', 'PlaceDetails', 'PlaceMetadata', 'PurgeBody', 'PurgeResponse', 'RecommendPlacesBody', 'RecommendPlacesBodyInputOption1', 'RecommendPlacesBodyInputOption1Type', 'RecommendPlacesResponse', 'RegisterViewResponse', 'RemoveCollaboratorBody', 'RemoveCollaboratorResponse', 'RemovePlacesBody', 'RemovePlacesResponse', 'RestoreBody', 'RestoreResponse', 'SearchAirportsResponse', 'SearchResponse', 'SearchUsersResponse', 'Section', 'SetFollowingBody', 'SetFollowingResponse', 'SetTripDestinationResponse', 'TripPlan', 'TripSummary', 'UpdateNotificationSettingsBody', 'UpdateNotificationSettingsResponse', 'UpdateTripViewSettingsBody', 'UpdateTripViewSettingsBodySettings', 'UpdateTripViewSettingsResponse', 'User', 'UserSummary']

AddChecklistSectionBody = TypedDict(
    'AddChecklistSectionBody',
    {
    'trip_plan_id': "int",
    'items': "list[str]",
    },
)

AddChecklistSectionResponse = TypedDict(
    'AddChecklistSectionResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

AddCollaboratorBody = TypedDict(
    'AddCollaboratorBody',
    {
    'user_id': "int",
    },
)

AddCollaboratorResponse = TypedDict(
    'AddCollaboratorResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

AddCommentBody = TypedDict(
    'AddCommentBody',
    {
    'text': "str",
    'parent_id': NotRequired["int | None"],
    },
)

AddCommentResponse = TypedDict(
    'AddCommentResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

AddPlacesBody = TypedDict(
    'AddPlacesBody',
    {
    'places': "list[AddPlacesBodyPlacesItem]",
    'duplicate_place_action': NotRequired["AddPlacesBodyDuplicatePlaceAction"],
    },
)

type AddPlacesBodyDuplicatePlaceAction = Literal['skip', 'add']

AddPlacesBodyPlacesItem = TypedDict(
    'AddPlacesBodyPlacesItem',
    {
    'place': "PlaceDetails",
    'text': NotRequired["dict[str, Any] | None"],
    },
)

AddPlacesResponse = TypedDict(
    'AddPlacesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'added_place_ids': NotRequired["list[str]"],
    },
)

Airline = TypedDict(
    'Airline',
    {
    'iata': NotRequired["str | None"],
    'icao': NotRequired["str | None"],
    'name': NotRequired["str"],
    'localized_name': NotRequired["str | None"],
    },
)

Airport = TypedDict(
    'Airport',
    {
    'name': NotRequired["str"],
    'iata': NotRequired["str | None"],
    'city_name': NotRequired["str | None"],
    'google_place': NotRequired["dict[str, Any] | None"],
    },
)

ApplyOpsBody = TypedDict(
    'ApplyOpsBody',
    {
    'ops': "list[Json0Op]",
    },
)

ApplyOpsResponse = TypedDict(
    'ApplyOpsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

AutocompletePlacesResponse = TypedDict(
    'AutocompletePlacesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[dict[str, Any]]"],
    },
)

AutocompleteResponse = TypedDict(
    'AutocompleteResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[Geo]"],
    },
)

AutofillDayBody = TypedDict(
    'AutofillDayBody',
    {
    'trip_plan_id': "int",
    'section_date': "str",
    'geo_id': "int",
    'language': NotRequired["str"],
    },
)

AutofillDayResponse = TypedDict(
    'AutofillDayResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

BrowseGuidesResponse = TypedDict(
    'BrowseGuidesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

CreateGuideFromTripResponse = TypedDict(
    'CreateGuideFromTripResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

CreateLoginTokenResponse = TypedDict(
    'CreateLoginTokenResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["str"],
    },
)

CreateShareKeyBody = TypedDict(
    'CreateShareKeyBody',
    {
    'permissions': "str",
    },
)

CreateShareKeyResponse = TypedDict(
    'CreateShareKeyResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

CreateTripBody = TypedDict(
    'CreateTripBody',
    {
    'geo_ids': "list[int]",
    'type': NotRequired["CreateTripBodyType"],
    'title': NotRequired["str | None"],
    'start_date': NotRequired["str | None"],
    'end_date': NotRequired["str | None"],
    'privacy': NotRequired["CreateTripBodyPrivacy"],
    'is_map_embed': NotRequired["bool"],
    'initial_maps_place_ids': NotRequired["list[str]"],
    'initial_sections': NotRequired["list[dict[str, Any]] | None"],
    'initial_email_id': NotRequired["int | None"],
    'autogenerate_itinerary_options': NotRequired["dict[str, Any] | None"],
    'language': NotRequired["str"],
    },
)

type CreateTripBodyPrivacy = Literal['public', 'friends', 'private']

type CreateTripBodyType = Literal['plan', 'guide']

CreateTripResponse = TypedDict(
    'CreateTripResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["CreateTripResponseData"],
    },
)

CreateTripResponseData = TypedDict(
    'CreateTripResponseData',
    {
    'key': NotRequired["str"],
    'view_key': NotRequired["str"],
    'id': NotRequired["int"],
    'title': NotRequired["str"],
    'created_section_ids': NotRequired["list[int]"],
    },
)

DeleteCommentResponse = TypedDict(
    'DeleteCommentResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

DeleteTripResponse = TypedDict(
    'DeleteTripResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

EditCommentBody = TypedDict(
    'EditCommentBody',
    {
    'text': "str",
    },
)

EditCommentResponse = TypedDict(
    'EditCommentResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

Failure = TypedDict(
    'Failure',
    {
    'success': NotRequired["bool"],
    'error': NotRequired["str"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)
"""Every response is HTTP 200; `success: false` carries `errTypes` and `messages`."""

FeaturedResponse = TypedDict(
    'FeaturedResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

FindCountryForIpResponse = TypedDict(
    'FindCountryForIpResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any] | None"],
    },
)

Geo = TypedDict(
    'Geo',
    {
    'id': NotRequired["int"],
    'name': NotRequired["str"],
    'state_name': NotRequired["str | None"],
    'country_name': NotRequired["str | None"],
    'depth': NotRequired["int | None"],
    'latitude': NotRequired["float | None"],
    'longitude': NotRequired["float | None"],
    'parent_id': NotRequired["int | None"],
    'popularity': NotRequired["float | None"],
    'subcategory': NotRequired["str | None"],
    'bounds': NotRequired["list[float] | None"],
    'image_key': NotRequired["str | None"],
    },
)
"""A destination (city, region, country)."""

GetAssistantChatResponse = TypedDict(
    'GetAssistantChatResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetCurrentUserResponse = TypedDict(
    'GetCurrentUserResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'user': NotRequired["User | None"],
    },
)

GetDiscountInfoResponse = TypedDict(
    'GetDiscountInfoResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any] | None"],
    },
)

GetDistinctionResponse = TypedDict(
    'GetDistinctionResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any] | None"],
    },
)

GetExplorePageResponse = TypedDict(
    'GetExplorePageResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetFeedResponse = TypedDict(
    'GetFeedResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetFollowingStateBody = TypedDict(
    'GetFollowingStateBody',
    {
    'user_ids': "list[int]",
    },
)

GetFollowingStateResponse = TypedDict(
    'GetFollowingStateResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetGeoDetailsResponse = TypedDict(
    'GetGeoDetailsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetGeoResponse = TypedDict(
    'GetGeoResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["Geo"],
    },
)

GetGlobalConfigResponse = TypedDict(
    'GetGlobalConfigResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetHomeResponse = TypedDict(
    'GetHomeResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'own_trip_plans': NotRequired["list[TripSummary]"],
    'own_guides': NotRequired["list[TripSummary]"],
    'friends_private_shared_trip_plans': NotRequired["list[TripSummary]"],
    'friends_trip_plans': NotRequired["list[TripSummary]"],
    'recommended_guides': NotRequired["list[TripSummary]"],
    },
)

GetJournalResponse = TypedDict(
    'GetJournalResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetLatestSubscriptionPriceResponse = TypedDict(
    'GetLatestSubscriptionPriceResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any] | None"],
    },
)

GetLeaderboardResponse = TypedDict(
    'GetLeaderboardResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'visit_geos_leaders': NotRequired["list[UserSummary]"],
    'countries_leaders': NotRequired["list[UserSummary]"],
    },
)

GetLikesBody = TypedDict(
    'GetLikesBody',
    {
    'keys': "list[str]",
    },
)

GetLikesResponse = TypedDict(
    'GetLikesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetMostRecentlyEditedResponse = TypedDict(
    'GetMostRecentlyEditedResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["TripSummary | None"],
    },
)

GetMyProfileResponse = TypedDict(
    'GetMyProfileResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'profile': NotRequired["dict[str, Any]"],
    'trip_plans': NotRequired["list[TripSummary]"],
    'deleted': NotRequired["list[TripSummary]"],
    'visit_geos': NotRequired["list[dict[str, Any]]"],
    },
)

GetNotificationSettingsResponse = TypedDict(
    'GetNotificationSettingsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any] | None"],
    },
)

GetPlaceCardResponse = TypedDict(
    'GetPlaceCardResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetPlaceDetailsResponse = TypedDict(
    'GetPlaceDetailsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["PlaceDetails"],
    },
)

GetPlacePhotosBody = TypedDict(
    'GetPlacePhotosBody',
    {
    'place': "PlaceDetails",
    },
)

GetPlacePhotosResponse = TypedDict(
    'GetPlacePhotosResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[dict[str, Any]]"],
    },
)

GetPlaceResponse = TypedDict(
    'GetPlaceResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetPlaceSnippetsResponse = TypedDict(
    'GetPlaceSnippetsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetPlacesMetadataResponse = TypedDict(
    'GetPlacesMetadataResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[PlaceMetadata]"],
    },
)

GetProfileResponse = TypedDict(
    'GetProfileResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'profile': NotRequired["dict[str, Any]"],
    'trip_plans': NotRequired["list[TripSummary]"],
    },
)

GetSessionPreferencesResponse = TypedDict(
    'GetSessionPreferencesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetSubscriptionInfoResponse = TypedDict(
    'GetSubscriptionInfoResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

GetTripPlannerPageResponse = TypedDict(
    'GetTripPlannerPageResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'geo': NotRequired["Geo"],
    'places': NotRequired["list[PlaceMetadata]"],
    },
)

GetTripResponse = TypedDict(
    'GetTripResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'trip_plan': NotRequired["TripPlan"],
    'resources': NotRequired["dict[str, Any]"],
    'guide_resources': NotRequired["dict[str, Any] | None"],
    'settings': NotRequired["dict[str, Any] | None"],
    },
)

InviteBody = TypedDict(
    'InviteBody',
    {
    'invitees': "list[dict[str, Any]]",
    'message': NotRequired["str | None"],
    },
)

InviteResponse = TypedDict(
    'InviteResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

IsUpdateRequiredResponse = TypedDict(
    'IsUpdateRequiredResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["bool"],
    },
)

IsUsernameTakenResponse = TypedDict(
    'IsUsernameTakenResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["bool"],
    },
)

Itinerary = TypedDict(
    'Itinerary',
    {
    'options': NotRequired["dict[str, Any] | None"],
    'budget': NotRequired["dict[str, Any] | None"],
    'journal': NotRequired["dict[str, Any] | None"],
    'sections': NotRequired["list[Section]"],
    },
)

Json0Op = TypedDict(
    'Json0Op',
    {
    'p': "list[Json0OpPItem]",
    'li': NotRequired["Any"],
    'ld': NotRequired["Any"],
    'lm': NotRequired["int"],
    'oi': NotRequired["Any"],
    'od': NotRequired["Any"],
    'na': NotRequired["float"],
    't': NotRequired["str"],
    'o': NotRequired["Any"],
    },
)
"""One json0 operation component. `p` is the path into the trip document (e.g. ["itinerary","sections",1,"blocks",0]); `li`/`ld` insert/delete a list item, `lm` moves it, `oi`/`od` insert/delete an object key, `t` + `o` apply a subtype (`text0` for the title, `rich-text` Quill deltas for notes)."""

type Json0OpPItem = str | int

LikeTripBody = TypedDict(
    'LikeTripBody',
    {
    'liked': "bool",
    },
)

LikeTripResponse = TypedDict(
    'LikeTripResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

ListAirlinesResponse = TypedDict(
    'ListAirlinesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[Airline]"],
    },
)

ListCommentVotersResponse = TypedDict(
    'ListCommentVotersResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[dict[str, Any]]"],
    },
)

ListCommentsResponse = TypedDict(
    'ListCommentsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[dict[str, Any]]"],
    },
)

ListCountriesResponse = TypedDict(
    'ListCountriesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[ListCountriesResponseDataItem]"],
    },
)

ListCountriesResponseDataItem = TypedDict(
    'ListCountriesResponseDataItem',
    {
    'id': NotRequired["int"],
    'name': NotRequired["str"],
    'country_code': NotRequired["str | None"],
    },
)

ListFollowedWhoVisitedResponse = TypedDict(
    'ListFollowedWhoVisitedResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[dict[str, Any]]"],
    },
)

ListFollowsResponse = TypedDict(
    'ListFollowsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

ListForwardedEmailsResponse = TypedDict(
    'ListForwardedEmailsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[dict[str, Any]]"],
    },
)

ListFriendsTripsResponse = TypedDict(
    'ListFriendsTripsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[TripSummary]"],
    },
)

ListGuidesForDestinationResponse = TypedDict(
    'ListGuidesForDestinationResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

ListInvitesResponse = TypedDict(
    'ListInvitesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[dict[str, Any]]"],
    },
)

ListItinerariesResponse = TypedDict(
    'ListItinerariesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

ListLinkedEmailsResponse = TypedDict(
    'ListLinkedEmailsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[dict[str, Any]]"],
    },
)

ListNotificationsResponse = TypedDict(
    'ListNotificationsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[Notification]"],
    'next_offset': NotRequired["int | None"],
    },
)

ListRecentlyViewedResponse = TypedDict(
    'ListRecentlyViewedResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[TripSummary]"],
    'next_offset': NotRequired["int | None"],
    },
)

ListTripImagesResponse = TypedDict(
    'ListTripImagesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[dict[str, Any]]"],
    },
)

ListTripPlacesResponse = TypedDict(
    'ListTripPlacesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["ListTripPlacesResponseData"],
    },
)

ListTripPlacesResponseData = TypedDict(
    'ListTripPlacesResponseData',
    {
    'sections': NotRequired["list[dict[str, Any]]"],
    'place_metadata': NotRequired["list[PlaceMetadata]"],
    },
)

ListTripSectionsResponse = TypedDict(
    'ListTripSectionsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[ListTripSectionsResponseDataItem]"],
    },
)

ListTripSectionsResponseDataItem = TypedDict(
    'ListTripSectionsResponseDataItem',
    {
    'id': NotRequired["int"],
    'display_heading': NotRequired["str | None"],
    'place_marker_color': NotRequired["str | None"],
    'type': NotRequired["str"],
    },
)

ListTripsResponse = TypedDict(
    'ListTripsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[TripSummary]"],
    'recently_opened': NotRequired["list[dict[str, Any]] | None"],
    },
)

ListWithGuidesResponse = TypedDict(
    'ListWithGuidesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[dict[str, Any]]"],
    },
)

MarkNotificationsReadBody = TypedDict(
    'MarkNotificationsReadBody',
    {
    'notification_ids': "list[int]",
    },
)

MarkNotificationsReadResponse = TypedDict(
    'MarkNotificationsReadResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

Notification = TypedDict(
    'Notification',
    {
    'id': NotRequired["int"],
    'read': NotRequired["bool | None"],
    'created_at': NotRequired["str | None"],
    'type': NotRequired["str"],
    'data': NotRequired["dict[str, Any] | None"],
    },
)

Ok = TypedDict(
    'Ok',
    {
    'success': NotRequired["bool"],
    },
)

PlaceDetails = TypedDict(
    'PlaceDetails',
    {
    'name': NotRequired["str"],
    'place_id': NotRequired["str"],
    'geometry': NotRequired["dict[str, Any] | None"],
    'formatted_address': NotRequired["str | None"],
    'rating': NotRequired["float | None"],
    'user_ratings_total': NotRequired["int | None"],
    'website': NotRequired["str | None"],
    'international_phone_number': NotRequired["str | None"],
    'opening_hours': NotRequired["dict[str, Any] | None"],
    'types': NotRequired["list[str] | None"],
    'url': NotRequired["str | None"],
    'photo_urls': NotRequired["list[str] | None"],
    },
)
"""Google Places details as Wanderlog stores them inside place blocks."""

PlaceMetadata = TypedDict(
    'PlaceMetadata',
    {
    'id': NotRequired["int"],
    'name': NotRequired["str"],
    'place_id': NotRequired["str | None"],
    'description': NotRequired["str | None"],
    'generated_description': NotRequired["str | None"],
    'categories': NotRequired["list[str] | None"],
    'address': NotRequired["str | None"],
    'rating': NotRequired["float | None"],
    'num_ratings': NotRequired["int | None"],
    },
)
"""Wanderlog's own place record (descriptions, categories, ratings)."""

PurgeBody = TypedDict(
    'PurgeBody',
    {
    'keys': "list[str]",
    },
)

PurgeResponse = TypedDict(
    'PurgeResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

RecommendPlacesBody = TypedDict(
    'RecommendPlacesBody',
    {
    'trip_plan_id': "int",
    'geo_id': "int",
    'input': NotRequired["RecommendPlacesBodyInputOption1 | None"],
    'excluding_place_ids': NotRequired["list[str]"],
    },
)

RecommendPlacesBodyInputOption1 = TypedDict(
    'RecommendPlacesBodyInputOption1',
    {
    'type': NotRequired["RecommendPlacesBodyInputOption1Type"],
    'bounds': NotRequired["list[float]"],
    },
)

type RecommendPlacesBodyInputOption1Type = Literal['bounds']

RecommendPlacesResponse = TypedDict(
    'RecommendPlacesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[dict[str, Any]]"],
    },
)

RegisterViewResponse = TypedDict(
    'RegisterViewResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

RemoveCollaboratorBody = TypedDict(
    'RemoveCollaboratorBody',
    {
    'user_id': "int",
    },
)

RemoveCollaboratorResponse = TypedDict(
    'RemoveCollaboratorResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

RemovePlacesBody = TypedDict(
    'RemovePlacesBody',
    {
    'place_ids': "list[str]",
    },
)

RemovePlacesResponse = TypedDict(
    'RemovePlacesResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

RestoreBody = TypedDict(
    'RestoreBody',
    {
    'keys': "list[str]",
    },
)

RestoreResponse = TypedDict(
    'RestoreResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

SearchAirportsResponse = TypedDict(
    'SearchAirportsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[Airport]"],
    },
)

SearchResponse = TypedDict(
    'SearchResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["dict[str, Any]"],
    },
)

SearchUsersResponse = TypedDict(
    'SearchUsersResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    'data': NotRequired["list[UserSummary]"],
    },
)

Section = TypedDict(
    'Section',
    {
    'id': NotRequired["int"],
    'type': NotRequired["str"],
    'mode': NotRequired["str | None"],
    'date': NotRequired["str | None"],
    'heading': NotRequired["str | None"],
    'text': NotRequired["dict[str, Any] | None"],
    'place_marker_color': NotRequired["str | None"],
    'place_marker_icon': NotRequired["str | None"],
    'blocks': NotRequired["list[dict[str, Any]] | None"],
    },
)
"""`type`: normal, textOnly, flights, rentalCars, lodging...; `mode`: placeList or dayPlan. Blocks are places, checklists, notes, flights, rental cars."""

SetFollowingBody = TypedDict(
    'SetFollowingBody',
    {
    'user_ids_to_follow': "list[int]",
    'following': "bool",
    },
)

SetFollowingResponse = TypedDict(
    'SetFollowingResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

SetTripDestinationResponse = TypedDict(
    'SetTripDestinationResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

TripPlan = TypedDict(
    'TripPlan',
    {
    'id': NotRequired["int"],
    'user_id': NotRequired["int | None"],
    'key': NotRequired["str | None"],
    'edit_key': NotRequired["str | None"],
    'view_key': NotRequired["str | None"],
    'suggest_key': NotRequired["str | None"],
    'journal_key': NotRequired["str | None"],
    'type': NotRequired["str | None"],
    'privacy': NotRequired["str | None"],
    'title': NotRequired["str | None"],
    'author_blurb': NotRequired["str | None"],
    'start_date': NotRequired["str | None"],
    'end_date': NotRequired["str | None"],
    'days': NotRequired["int | None"],
    'place_count': NotRequired["int | None"],
    'schema_version': NotRequired["int | None"],
    'contributors': NotRequired["list[dict[str, Any]] | None"],
    'editors': NotRequired["list[dict[str, Any]] | None"],
    'itinerary': NotRequired["Itinerary | None"],
    },
)
"""The whole trip document (the ShareDB `TripPlans` document). Edit it with `trips apply-ops` using json0 paths into this structure."""

TripSummary = TypedDict(
    'TripSummary',
    {
    'id': NotRequired["int"],
    'key': NotRequired["str"],
    'key_type': NotRequired["str | None"],
    'journal_key': NotRequired["str | None"],
    'type': NotRequired["str | None"],
    'title': NotRequired["str | None"],
    'user': NotRequired["UserSummary | None"],
    'edited_at': NotRequired["str | None"],
    'created_at': NotRequired["str | None"],
    'opened_at': NotRequired["str | None"],
    'start_date': NotRequired["str | None"],
    'end_date': NotRequired["str | None"],
    'place_count': NotRequired["int | None"],
    'view_count': NotRequired["int | None"],
    'like_count': NotRequired["int | None"],
    'header_image_key': NotRequired["str | None"],
    'collaborators': NotRequired["list[dict[str, Any]] | None"],
    'item_type': NotRequired["str | None"],
    'is_draft': NotRequired["bool | None"],
    },
)
"""One row of a trip list. `key` is the trip's edit key, used by every trip command."""

UpdateNotificationSettingsBody = TypedDict(
    'UpdateNotificationSettingsBody',
    {
    'notification_settings': "dict[str, Any]",
    },
)

UpdateNotificationSettingsResponse = TypedDict(
    'UpdateNotificationSettingsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

UpdateTripViewSettingsBody = TypedDict(
    'UpdateTripViewSettingsBody',
    {
    'settings': "UpdateTripViewSettingsBodySettings",
    },
)

UpdateTripViewSettingsBodySettings = TypedDict(
    'UpdateTripViewSettingsBodySettings',
    {
    'web_collapsed_sections': NotRequired["dict[str, Any]"],
    'mobile_collapsed_sections': NotRequired["dict[str, Any]"],
    'last_currency_code': NotRequired["str"],
    },
)

UpdateTripViewSettingsResponse = TypedDict(
    'UpdateTripViewSettingsResponse',
    {
    'success': NotRequired["bool"],
    'messages': NotRequired["list[str]"],
    'err_types': NotRequired["list[str]"],
    },
)

User = TypedDict(
    'User',
    {
    'id': NotRequired["int"],
    'username': NotRequired["str"],
    'name': NotRequired["str | None"],
    'email': NotRequired["str | None"],
    'profile_picture_key': NotRequired["str | None"],
    'is_pro_user': NotRequired["bool | None"],
    'activated': NotRequired["bool | None"],
    'utc_offset': NotRequired["float | None"],
    'role': NotRequired["str | None"],
    'created_at': NotRequired["str | None"],
    },
)
"""The signed-in account."""

UserSummary = TypedDict(
    'UserSummary',
    {
    'id': NotRequired["int"],
    'username': NotRequired["str"],
    'name': NotRequired["str | None"],
    'profile_picture_key': NotRequired["str | None"],
    'visit_geos_count': NotRequired["int | None"],
    'countries_count': NotRequired["int | None"],
    'show_profile_pro_badge': NotRequired["bool | None"],
    'is_pro_user': NotRequired["bool | None"],
    },
)
