"""Build contracts/wanderlog.yaml: the source of the hand-maintained Wanderlog contract.

Edit the spec below, then run `uv run python scripts/build_contract.py contracts/wanderlog.yaml`
and `uv run codapact generate`. tests/test_contract.py fails when the two drift apart.
"""

from __future__ import annotations

import json
import sys

import yaml

OBJ = {"type": "object", "additionalProperties": True}
STR = {"type": "string"}
INT = {"type": "integer"}
BOOL = {"type": "boolean"}
NUM = {"type": "number"}


def arr(items):
    return {"type": "array", "items": items}


def ref(name):
    return {"$ref": f"#/components/schemas/{name}"}


def nullable(schema):
    return {"anyOf": [schema, {"type": "null"}]}


def obj(props, required=(), extra=True, description=None):
    out = {"type": "object", "properties": props, "additionalProperties": extra}
    if required:
        out["required"] = list(required)
    if description:
        out["description"] = description
    return out


SCHEMAS = {
    "Failure": obj(
        {
            "success": BOOL,
            "error": STR,
            "messages": arr(STR),
            "errTypes": arr(STR),
        },
        description="Every response is HTTP 200; `success: false` carries `errTypes` and `messages`.",
    ),
    "Ok": obj({"success": BOOL}),
    "UserSummary": obj(
        {
            "id": INT,
            "username": STR,
            "name": nullable(STR),
            "profilePictureKey": nullable(STR),
            "visitGeosCount": nullable(INT),
            "countriesCount": nullable(INT),
            "showProfileProBadge": nullable(BOOL),
            "isProUser": nullable(BOOL),
        }
    ),
    "User": obj(
        {
            "id": INT,
            "username": STR,
            "name": nullable(STR),
            "email": nullable(STR),
            "profilePictureKey": nullable(STR),
            "isProUser": nullable(BOOL),
            "activated": nullable(BOOL),
            "utcOffset": nullable(NUM),
            "role": nullable(STR),
            "createdAt": nullable(STR),
        },
        description="The signed-in account.",
    ),
    "TripSummary": obj(
        {
            "id": INT,
            "key": STR,
            "keyType": nullable(STR),
            "journalKey": nullable(STR),
            "type": nullable(STR),
            "title": nullable(STR),
            "user": nullable(ref("UserSummary")),
            "editedAt": nullable(STR),
            "createdAt": nullable(STR),
            "openedAt": nullable(STR),
            "startDate": nullable(STR),
            "endDate": nullable(STR),
            "placeCount": nullable(INT),
            "viewCount": nullable(INT),
            "likeCount": nullable(INT),
            "headerImageKey": nullable(STR),
            "collaborators": nullable(arr(OBJ)),
            "itemType": nullable(STR),
            "isDraft": nullable(BOOL),
        },
        description="One row of a trip list. `key` is the trip's edit key, used by every trip command.",
    ),
    "TripPlan": obj(
        {
            "id": INT,
            "userId": nullable(INT),
            "key": nullable(STR),
            "editKey": nullable(STR),
            "viewKey": nullable(STR),
            "suggestKey": nullable(STR),
            "journalKey": nullable(STR),
            "type": nullable(STR),
            "privacy": nullable(STR),
            "title": nullable(STR),
            "authorBlurb": nullable(STR),
            "startDate": nullable(STR),
            "endDate": nullable(STR),
            "days": nullable(INT),
            "placeCount": nullable(INT),
            "schemaVersion": nullable(INT),
            "contributors": nullable(arr(OBJ)),
            "editors": nullable(arr(OBJ)),
            "itinerary": nullable(ref("Itinerary")),
        },
        description=(
            "The whole trip document (the ShareDB `TripPlans` document). Edit it with "
            "`trips apply-ops` using json0 paths into this structure."
        ),
    ),
    "Itinerary": obj(
        {
            "options": nullable(OBJ),
            "budget": nullable(OBJ),
            "journal": nullable(OBJ),
            "sections": arr(ref("Section")),
        }
    ),
    "Section": obj(
        {
            "id": INT,
            "type": STR,
            "mode": nullable(STR),
            "date": nullable(STR),
            "heading": nullable(STR),
            "text": nullable(OBJ),
            "placeMarkerColor": nullable(STR),
            "placeMarkerIcon": nullable(STR),
            "blocks": nullable(arr(OBJ)),
        },
        description=(
            "`type`: normal, textOnly, flights, rentalCars, lodging...; `mode`: placeList or "
            "dayPlan. Blocks are places, checklists, notes, flights, rental cars."
        ),
    ),
    "Geo": obj(
        {
            "id": INT,
            "name": STR,
            "stateName": nullable(STR),
            "countryName": nullable(STR),
            "depth": nullable(INT),
            "latitude": nullable(NUM),
            "longitude": nullable(NUM),
            "parentId": nullable(INT),
            "popularity": nullable(NUM),
            "subcategory": nullable(STR),
            "bounds": nullable(arr(NUM)),
            "imageKey": nullable(STR),
        },
        description="A destination (city, region, country).",
    ),
    "PlaceDetails": obj(
        {
            "name": STR,
            "place_id": STR,
            "geometry": nullable(OBJ),
            "formatted_address": nullable(STR),
            "rating": nullable(NUM),
            "user_ratings_total": nullable(INT),
            "website": nullable(STR),
            "international_phone_number": nullable(STR),
            "opening_hours": nullable(OBJ),
            "types": nullable(arr(STR)),
            "url": nullable(STR),
            "photo_urls": nullable(arr(STR)),
        },
        description="Google Places details as Wanderlog stores them inside place blocks.",
    ),
    "PlaceMetadata": obj(
        {
            "id": INT,
            "name": STR,
            "placeId": nullable(STR),
            "description": nullable(STR),
            "generatedDescription": nullable(STR),
            "categories": nullable(arr(STR)),
            "address": nullable(STR),
            "rating": nullable(NUM),
            "numRatings": nullable(INT),
        },
        description="Wanderlog's own place record (descriptions, categories, ratings).",
    ),
    "Airport": obj({"name": STR, "iata": nullable(STR), "cityName": nullable(STR), "googlePlace": nullable(OBJ)}),
    "Airline": obj({"iata": nullable(STR), "icao": nullable(STR), "name": STR, "localizedName": nullable(STR)}),
    "Notification": obj({"id": INT, "read": nullable(BOOL), "createdAt": nullable(STR), "type": STR, "data": nullable(OBJ)}),
    "Json0Op": obj(
        {
            "p": arr({"anyOf": [STR, INT]}),
            "li": {},
            "ld": {},
            "lm": INT,
            "oi": {},
            "od": {},
            "na": NUM,
            "t": STR,
            "o": {},
        },
        required=["p"],
        description=(
            "One json0 operation component. `p` is the path into the trip document "
            "(e.g. [\"itinerary\",\"sections\",1,\"blocks\",0]); `li`/`ld` insert/delete a list "
            "item, `lm` moves it, `oi`/`od` insert/delete an object key, `t` + `o` apply a "
            "subtype (`text0` for the title, `rich-text` Quill deltas for notes)."
        ),
    ),
}


def env(payload: dict, description: str | None = None) -> dict:
    """Response envelope: success plus payload keys (none required: failures share it)."""
    return obj({"success": BOOL, "messages": arr(STR), "errTypes": arr(STR), **payload}, description=description)


def P(name, where="query", schema=STR, required=False, description=None, default=None):
    p = {"name": name, "in": where, "schema": dict(schema)}
    if where == "path":
        required = True
        if p["schema"].get("type") == "string":
            p["schema"]["minLength"] = 1  # an empty segment hits another route
    if required:
        p["required"] = True
    if description:
        p["description"] = description
    if default is not None:
        p["schema"]["default"] = default
    return p


KEY = P("key", "path", description="Trip edit key (`key` in `trips list`; the 16-character id in the trip URL)")
TRIP_ID = lambda req=True: P("tripPlanId", schema=INT, required=req, description="Numeric trip id (`id` in `trips list`)")  # noqa: E731

OPS: list[dict] = []


def op(method, path, op_id, tag, summary, *, params=(), body=None, resp=None, auth="required", description=None, csv=False):
    OPS.append(
        dict(method=method, path=path, op_id=op_id, tag=tag, summary=summary, params=list(params), body=body,
             resp=resp or env({}), auth=auth, description=description, csv=csv)
    )


# ---------------------------------------------------------------- account
op("get", "/api/user", "getCurrentUser", "account", "The signed-in account",
   resp=env({"user": nullable(ref("User"))}),
   description="`user` is null when the session is not signed in (the CLI reports that as an auth error).")
op("post", "/api/user/loginToken", "createLoginToken", "account", "Create a one-time login token for another device",
   resp=env({"data": STR}),
   description="Exchanging the token signs another client in as you (`auth login --scheme account --field ...`). Treat it as a password.")
op("get", "/api/user/emails", "listLinkedEmails", "account", "Mailboxes linked for forwarding reservations",
   resp=env({"data": arr(OBJ)}))
op("get", "/api/user/notification/settings", "getNotificationSettings", "account", "Notification settings",
   resp=env({"data": nullable(OBJ)}))
op("post", "/api/user/notification/settings", "updateNotificationSettings", "account", "Change notification settings",
   body=obj({"notificationSettings": OBJ}, required=["notificationSettings"]))
op("get", "/api/user/isUsernameTaken/{username}", "isUsernameTaken", "account", "Whether a username is taken",
   params=[P("username", "path")], resp=env({"data": BOOL}), auth="optional")
op("get", "/api/sessionStore", "getSessionPreferences", "account", "Units, date, time and currency preferences",
   resp=env({"data": OBJ}), auth="optional")
op("get", "/api/config/globalConfig", "getGlobalConfig", "account", "Site-wide feature flags",
   resp=env({"data": OBJ}), auth="optional")

# ---------------------------------------------------------------- notifications
op("get", "/api/user/notifications", "listNotifications", "notifications", "Your notifications, newest first",
   params=[P("offset", schema=INT, description="`nextOffset` from the previous page")],
   resp=env({"data": arr(ref("Notification")), "nextOffset": nullable(INT)}))
op("post", "/api/user/notifications/markRead", "markNotificationsRead", "notifications", "Mark notifications read",
   body=obj({"notificationIds": arr(INT)}, required=["notificationIds"]))

# ---------------------------------------------------------------- users / social
op("get", "/api/user/autocomplete/{query}", "searchUsers", "users", "Find users by name or username",
   params=[P("query", "path")], resp=env({"data": arr(ref("UserSummary"))}))
op("get", "/api/user/leaderboard", "getLeaderboard", "users", "Most-travelled users",
   resp=env({"visitGeosLeaders": arr(ref("UserSummary")), "countriesLeaders": arr(ref("UserSummary"))}), auth="optional")
op("get", "/api/user/{userId}/follows", "listFollows", "users", "Who a user follows and is followed by",
   params=[P("userId", "path", INT)], resp=env({"data": OBJ}))
op("post", "/api/user/following/list", "getFollowingState", "users", "Whether you follow each of these users",
   body=obj({"userIds": arr(INT)}, required=["userIds"]), resp=env({"data": OBJ}))
op("get", "/api/user/following/visitedGeo/{geoId}", "listFollowedWhoVisited", "users", "People you follow who visited a destination",
   params=[P("geoId", "path", INT)], resp=env({"data": arr(OBJ)}))
op("post", "/api/user/followingMultiple", "setFollowing", "users", "Follow or unfollow users",
   body=obj({"userIdsToFollow": arr(INT), "following": BOOL}, required=["userIdsToFollow", "following"]))

# ---------------------------------------------------------------- profiles
op("get", "/api/tripPlans/myProfile/", "getMyProfile", "profiles", "Your profile, your trips and guides, and the trash",
   resp=env({"profile": OBJ, "tripPlans": arr(ref("TripSummary")), "deleted": arr(ref("TripSummary")), "visitGeos": arr(OBJ)}),
   description="`deleted` lists trips in the trash (restore with `trash restore`).")
op("get", "/api/tripPlans/profile/byUsername/{username}", "getProfile", "profiles", "A user's public profile and trips",
   params=[P("username", "path")],
   resp=env({"profile": OBJ, "tripPlans": arr(ref("TripSummary"))}), auth="optional")

# ---------------------------------------------------------------- trips
op("get", "/api/tripPlans", "listTrips", "trips", "Your trips (plans and guides you own or edit)",
   resp=env({"data": arr(ref("TripSummary")), "recentlyOpened": nullable(arr(OBJ))}))
op("get", "/api/tripPlans/home", "getHome", "trips", "Home page: your trips, shared trips, guides",
   resp=env({"ownTripPlans": arr(ref("TripSummary")), "ownGuides": arr(ref("TripSummary")),
             "friendsPrivateSharedTripPlans": arr(ref("TripSummary")), "friendsTripPlans": arr(ref("TripSummary")),
             "recommendedGuides": arr(ref("TripSummary"))}))
op("get", "/api/tripPlans/history", "listRecentlyViewed", "trips", "Trips and guides you viewed recently",
   params=[P("offset", schema=INT, description="`nextOffset` from the previous page")],
   resp=env({"data": arr(ref("TripSummary")), "nextOffset": nullable(INT)}))
op("get", "/api/tripPlans/feed/v2", "getFeed", "trips", "Activity feed (friends' trips, upcoming trip)",
   resp=env({"data": OBJ}))
op("get", "/api/tripPlans/feed/mostRecentlyEdited", "getMostRecentlyEdited", "trips", "The trip you edited last",
   resp=env({"data": nullable(ref("TripSummary"))}))
op("get", "/api/tripPlans/friendsPlans", "listFriendsTrips", "trips", "Trips by people you follow",
   resp=env({"data": arr(ref("TripSummary"))}))
op("post", "/api/tripPlans", "createTrip", "trips", "Create a trip plan",
   body=obj({
       "geoIds": {**arr(INT), "description": "Destination ids (`geo autocomplete`)"},
       "type": {**STR, "enum": ["plan", "guide"], "default": "plan"},
       "title": nullable(STR),
       "startDate": {**nullable(STR), "description": "YYYY-MM-DD"},
       "endDate": {**nullable(STR), "description": "YYYY-MM-DD"},
       "privacy": {**STR, "enum": ["public", "friends", "private"], "default": "friends"},
       "isMapEmbed": {**BOOL, "default": False},
       "initialMapsPlaceIds": {**arr(STR), "default": []},
       "initialSections": {**nullable(arr(OBJ)), "default": None},
       "initialEmailId": {**nullable(INT), "default": None},
       "autogenerateItineraryOptions": {**nullable(OBJ), "default": None},
       "language": {**STR, "default": "en"},
   }, required=["geoIds"]),
   resp=env({"data": obj({"key": STR, "viewKey": STR, "id": INT, "title": STR, "createdSectionIds": arr(INT)})}))
op("get", "/api/tripPlans/{key}", "getTrip", "trips", "A whole trip: itinerary, places, budget, checklists",
   params=[KEY, P("clientSchemaVersion", schema=INT, default=2, description="Trip schema the client understands"),
           P("registerView", schema=BOOL, description="Count this as a view")],
   resp=env({"tripPlan": ref("TripPlan"), "resources": OBJ, "guideResources": nullable(OBJ), "settings": nullable(OBJ)}),
   auth="optional",
   description="Works without signing in when you have the key: a trip key grants access by itself.")
op("delete", "/api/tripPlans/{key}", "deleteTrip", "trips", "Move a trip to the trash",
   params=[KEY], description="Recoverable with `trash restore` until purged.")
op("get", "/api/tripPlans/{key}/places", "listTripPlaces", "trips", "Places in a trip, by section, with metadata",
   params=[KEY], resp=env({"data": obj({"sections": arr(OBJ), "placeMetadata": arr(ref("PlaceMetadata"))})}), auth="optional")
op("get", "/api/tripPlans/{key}/sections", "listTripSections", "trips", "Section ids and headings (targets for adding places)",
   params=[KEY], resp=env({"data": arr(obj({"id": INT, "displayHeading": nullable(STR), "placeMarkerColor": nullable(STR), "type": STR}))}),
   auth="optional")
op("get", "/api/tripPlans/{key}/images", "listTripImages", "trips", "Images attached to a trip",
   params=[KEY], resp=env({"data": arr(OBJ)}), auth="optional")
op("get", "/api/tripPlans/{key}/forwardedEmails", "listForwardedEmails", "trips", "Reservation emails forwarded to the trip",
   params=[KEY], resp=env({"data": arr(OBJ)}))
op("get", "/api/tripPlans/{key}/expensesAsCSV", "exportExpenses", "trips", "Budget expenses as CSV",
   params=[KEY], csv=True,
   description="Columns: ID, Date, Expense, Amount, Currency, Category, Paid by, then one column per traveller.")
op("get", "/api/tripPlans/{key}/updateRequired", "isUpdateRequired", "trips", "Whether a client schema is too old for the trip",
   params=[KEY, P("clientSchemaVersion", schema=INT, default=2)], resp=env({"data": BOOL}), auth="optional")
op("get", "/api/tripPlans/{key}/distinction", "getDistinction", "trips", "A guide's badge",
   params=[KEY], resp=env({"data": nullable(OBJ)}), auth="optional")
op("post", "/api/tripPlans/{key}/settings", "updateTripViewSettings", "trips", "Your view settings for a trip (collapsed sections, currency)",
   params=[KEY], body=obj({"settings": obj({"webCollapsedSections": OBJ, "mobileCollapsedSections": OBJ, "lastCurrencyCode": STR})},
                          required=["settings"]))
op("post", "/api/tripPlans/{key}/registerView", "registerView", "trips", "Record a view of a trip or guide",
   params=[KEY], auth="optional")
op("post", "/api/tripPlans/{key}/like", "likeTrip", "trips", "Like or unlike a guide",
   params=[KEY], body=obj({"liked": BOOL}, required=["liked"]))
op("post", "/api/tripPlans/likes", "getLikes", "trips", "Your like state for several trips",
   body=obj({"keys": arr(STR)}, required=["keys"]), resp=env({"data": OBJ}))
op("post", "/api/tripPlans/{key}/createGuideFromTripPlan", "createGuideFromTrip", "trips", "Copy a trip into a new guide",
   params=[KEY], resp=env({"data": OBJ}))
op("post", "/api/tripPlans/{key}/updateTripPlanGeo/{geoId}", "setTripDestination", "trips", "Change a trip's main destination",
   params=[KEY, P("geoId", "path", INT)])
op("get", "/api/tripPlans/viewOnlyJournal/{journalKey}", "getJournal", "trips", "A trip's travel journal (read-only view)",
   params=[P("journalKey", "path")], resp=env({"data": OBJ}), auth="optional")

# ---------------------------------------------------------------- trip editing
op("post", "/api/tripPlans/{key}/applyOps", "applyOps", "edit", "Apply json0 operations to a trip document",
   params=[KEY], body=obj({"ops": arr(ref("Json0Op"))}, required=["ops"]),
   description=(
       "The server applies the ops to the latest version of the trip and pushes them to open "
       "browser tabs. Paths are positional: run `trips get` right before writing so indexes are "
       "current. Examples: rename `[{\"p\":[\"title\"],\"t\":\"text0\",\"o\":[{\"p\":0,\"i\":\"Day 1 \"}]}]`; "
       "move a block `[{\"p\":[\"itinerary\",\"sections\",1,\"blocks\",3],\"lm\":0}]`."
   ))
op("post", "/api/tripPlans/{key}/sections/{sectionId}/places", "addPlaces", "edit", "Add places to a section",
   params=[KEY, P("sectionId", "path", INT)],
   body=obj({
       "places": arr(obj({"place": ref("PlaceDetails"), "text": nullable(OBJ)}, required=["place"])),
       "duplicatePlaceAction": {**STR, "enum": ["skip", "add"], "default": "skip"},
   }, required=["places"]),
   resp=env({"addedPlaceIds": arr(STR)}),
   description="`place` is the `data` of `places details` for a Google place id; `text` is an optional Quill delta note.")
op("delete", "/api/tripPlans/{key}/sections/{sectionId}/places", "removePlaces", "edit", "Remove places from a section",
   params=[KEY, P("sectionId", "path", INT)], body=obj({"placeIds": arr(STR)}, required=["placeIds"]))
op("post", "/api/tripPlans/checklistSection", "addChecklistSection", "edit", "Add a checklist section to a trip",
   body=obj({"tripPlanId": INT, "items": arr(STR)}, required=["tripPlanId", "items"]))
op("post", "/api/tripPlans/autofillDay", "autofillDay", "edit", "Fill a day with suggested places",
   body=obj({"tripPlanId": INT, "sectionDate": STR, "geoId": INT, "language": {**STR, "default": "en"}},
            required=["tripPlanId", "sectionDate", "geoId"]))

# ---------------------------------------------------------------- sharing
op("get", "/api/tripPlans/{key}/invites", "listInvites", "sharing", "Pending invitations to a trip",
   params=[KEY], resp=env({"data": arr(OBJ)}))
op("post", "/api/tripPlans/{key}/invite", "invite", "sharing", "Invite people to edit a trip",
   params=[KEY], body=obj({"invitees": arr(OBJ), "message": nullable(STR)}, required=["invitees"]),
   description="Sends invitation emails.")
op("post", "/api/tripPlans/{key}/collaborator", "addCollaborator", "sharing", "Add a collaborator by user id",
   params=[KEY], body=obj({"userId": INT}, required=["userId"]))
op("delete", "/api/tripPlans/{key}/collaborator", "removeCollaborator", "sharing", "Remove a collaborator",
   params=[KEY], body=obj({"userId": INT}, required=["userId"]))
op("post", "/api/tripPlans/{key}/shareKey", "createShareKey", "sharing", "Create a share link key",
   params=[KEY], body=obj({"permissions": STR}, required=["permissions"]), resp=env({"data": OBJ}))

# ---------------------------------------------------------------- comments
op("get", "/api/tripPlans/{key}/comments", "listComments", "comments", "Comments on a trip or guide",
   params=[KEY], resp=env({"data": arr(OBJ)}), auth="optional")
op("post", "/api/tripPlans/{key}/comments", "addComment", "comments", "Comment on a trip or guide",
   params=[KEY], body=obj({"text": STR, "parentId": nullable(INT)}, required=["text"]), resp=env({"data": OBJ}))
op("post", "/api/comments/{commentId}", "editComment", "comments", "Edit your comment",
   params=[P("commentId", "path", INT)], body=obj({"text": STR}, required=["text"]))
op("delete", "/api/comments/{commentId}", "deleteComment", "comments", "Delete your comment",
   params=[P("commentId", "path", INT)])
op("get", "/api/comments/{commentId}/voters", "listCommentVoters", "comments", "Who voted on a comment",
   params=[P("commentId", "path", INT)], resp=env({"data": arr(OBJ)}), auth="optional")

# ---------------------------------------------------------------- trash
op("post", "/api/tripPlans/restore", "restore", "trash", "Restore trips from the trash",
   body=obj({"keys": arr(STR)}, required=["keys"]),
   description="Trips in the trash are listed under `deleted` in `profiles get-my`.")
op("post", "/api/tripPlans/deleteFromTrash", "purge", "trash", "Permanently delete trips from the trash",
   body=obj({"keys": arr(STR)}, required=["keys"]), description="Cannot be undone.")

# ---------------------------------------------------------------- guides
op("get", "/api/tripPlans/browse/guides", "browseGuides", "guides", "Popular guides and guide counts by destination",
   resp=env({"data": OBJ}), auth="optional")
op("get", "/api/tripPlans/browse/guides/{geoId}", "listGuidesForDestination", "guides", "Guides for a destination and nearby ones",
   params=[P("geoId", "path", INT)], resp=env({"data": OBJ}), auth="optional")
op("get", "/api/tripPlans/landingPage/guides", "featured", "guides", "Featured guides",
   resp=env({"data": arr(ref("TripSummary"))}), auth="optional")

# ---------------------------------------------------------------- places
op("get", "/api/placesAPI/autocomplete/v2", "autocompletePlaces", "places", "Search places by name near a point",
   params=[P("request", required=True, schema=OBJ,
             description='JSON: {"input": "louvre", "sessiontoken": "<uuid>", "location": {"latitude": 48.86, "longitude": 2.35}, "radius": 50000, "language": "en"}')],
   resp=env({"data": arr(OBJ)}), auth="optional",
   description="Results carry `place_id`; get the full record with `places details`. `location` and `radius` are required.")
op("get", "/api/placesAPI/getPlaceDetails/v2", "getPlaceDetails", "places", "Google place details by place id",
   params=[P("placeId", required=True), P("language", default="en")], resp=env({"data": ref("PlaceDetails")}), auth="optional")
op("get", "/api/placesAPI/getPlaceDetailsAndCardData", "getPlaceCard", "places", "Place details plus Wanderlog's card data",
   params=[P("placeId", required=True), P("language", default="en")], resp=env({"data": OBJ}), auth="optional")
op("get", "/api/places/metadata", "getPlacesMetadata", "places", "Wanderlog metadata for places in a list",
   params=[P("placeIds", required=True, description="Comma-separated Google place ids"),
           P("listId", description="Trip id"), P("listType", default="tripPlan"),
           P("ensurePlaceDetailsAreFresh", schema=BOOL), P("includeNeedsBooking", schema=BOOL)],
   resp=env({"data": arr(ref("PlaceMetadata"))}), auth="optional")
op("get", "/api/places/{placeId}", "getPlace", "places", "A Wanderlog place page: reviews summary, tips, booking",
   params=[P("placeId", "path", INT, description="Wanderlog place id (`id` in place metadata)")], resp=env({"data": OBJ}), auth="optional")
op("get", "/api/places/snippets/{placeId}", "getPlaceSnippets", "places", "Web snippets about a place",
   params=[P("placeId", "path", INT)], resp=env({"data": OBJ}), auth="optional")
op("post", "/api/placePhotos/{placeId}", "getPlacePhotos", "places", "Photo URLs for a place",
   params=[P("placeId", "path", description="Google place id")], body=obj({"place": ref("PlaceDetails")}, required=["place"]),
   resp=env({"data": arr(OBJ)}), auth="optional")
op("post", "/api/recommendations/v2", "recommendPlaces", "places", "Suggested places for a trip",
   body=obj({"tripPlanId": INT, "geoId": INT,
             "input": {**nullable(obj({"type": {**STR, "enum": ["bounds"]}, "bounds": arr(NUM)})), "default": None},
             "excludingPlaceIds": {**arr(STR), "default": []}}, required=["tripPlanId", "geoId"]),
   resp=env({"data": arr(OBJ)}))

# ---------------------------------------------------------------- geo
op("get", "/api/geo/autocomplete/{query}", "autocomplete", "geo", "Find destinations by name",
   params=[P("query", "path")], resp=env({"data": arr(ref("Geo"))}), auth="optional")
op("get", "/api/geo/autocompleteGeoAndUser/{query}", "search", "geo", "Find destinations and users (site search)",
   params=[P("query", "path")], resp=env({"data": OBJ}), auth="optional")
op("get", "/api/geo/{geoId}/minimalGeo", "getGeo", "geo", "A destination's basic record",
   params=[P("geoId", "path", INT)], resp=env({"data": ref("Geo")}), auth="optional")
op("get", "/api/geo/{geoId}/clientGeo", "getGeoDetails", "geo", "A destination with client fields",
   params=[P("geoId", "path", INT)], resp=env({"data": OBJ}), auth="optional")
op("get", "/api/geo/{geoId}/explorePage", "getExplorePage", "geo", "Explore page: nearby places, lists, categories",
   params=[P("geoId", "path", INT)], resp=env({"data": OBJ}), auth="optional")
op("get", "/api/geo/{geoId}/tripPlannerPage", "getTripPlannerPage", "geo", "Top places for planning a trip to a destination",
   params=[P("geoId", "path", INT)], resp=env({"geo": ref("Geo"), "places": arr(ref("PlaceMetadata"))}), auth="optional")
op("get", "/api/geo/itineraries/{geoId}", "listItineraries", "geo", "Sample itineraries for a destination",
   params=[P("geoId", "path", INT)], resp=env({"data": OBJ}), auth="optional")
op("get", "/api/geo/countries", "listCountries", "geo", "All countries",
   resp=env({"data": arr(obj({"id": INT, "name": STR, "countryCode": nullable(STR)}))}), auth="optional")
op("get", "/api/geo/geosWithGoodGuides", "listWithGuides", "geo", "Destinations that have good guides",
   resp=env({"data": arr(OBJ)}), auth="optional")
op("get", "/api/geo/findCountryForIP", "findCountryForIp", "geo", "The country of your IP address",
   resp=env({"data": nullable({**STR, "description": "Two-letter country code"})}), auth="optional")

# ---------------------------------------------------------------- flights
op("get", "/api/flights/allAirlines", "listAirlines", "flights", "All airlines (IATA/ICAO codes)",
   resp=env({"data": arr(ref("Airline"))}), auth="optional")
op("get", "/api/flights/autocompleteAirportWithLocation/{query}", "searchAirports", "flights", "Find airports by code, name or city",
   params=[P("query", "path")], resp=env({"data": arr(ref("Airport"))}), auth="optional")

# ---------------------------------------------------------------- assistant
op("get", "/api/chat/tripPlanAssistant/initialChatWithItems", "getAssistantChat", "assistant", "The AI trip assistant's active chat for a trip",
   params=[TRIP_ID()], resp=env({"data": OBJ}))

# ---------------------------------------------------------------- subscription
op("get", "/api/payments/subscriptionsInfo", "getSubscriptionInfo", "subscription", "Wanderlog Pro plans and your subscription",
   resp=env({"data": OBJ}))
op("get", "/api/payments/discountInfo/v2", "getDiscountInfo", "subscription", "Current Pro discount",
   resp=env({"data": nullable(OBJ)}))
op("get", "/api/payments/latestSubscriptionPrice", "getLatestSubscriptionPrice", "subscription", "Current Pro price",
   resp=env({"data": nullable(OBJ)}))

TAGS = {
    "account": "Your account, preferences and login tokens",
    "notifications": "Notifications",
    "users": "Other travellers: search, follows, leaderboard",
    "profiles": "Profiles and their trips; your trash",
    "trips": "Trip plans: list, create, read, delete",
    "edit": "Change a trip: json0 operations, places, checklists",
    "sharing": "Invitations, collaborators and share links",
    "comments": "Comments on trips and guides",
    "trash": "Restore or purge deleted trips",
    "guides": "Browse travel guides",
    "places": "Search places and read place details",
    "geo": "Destinations",
    "flights": "Airlines and airports",
    "assistant": "AI trip assistant",
    "subscription": "Wanderlog Pro",
}


def build() -> dict:
    paths: dict = {}
    for o in OPS:
        item = paths.setdefault(o["path"], {})
        operation = {
            "operationId": o["op_id"],
            "tags": [o["tag"]],
            "summary": o["summary"],
        }
        if o["description"]:
            operation["description"] = o["description"]
        if o["params"]:
            operation["parameters"] = o["params"]
        if o["body"] is not None:
            operation["requestBody"] = {"required": True, "content": {"application/json": {"schema": o["body"]}}}
        if o["csv"]:
            content = {"text/csv": {"schema": STR}}
        else:
            content = {"application/json": {"schema": o["resp"]}}
        operation["responses"] = {"200": {"description": "OK (also failures: check `success`)", "content": content}}
        if o["auth"] == "optional":
            operation["security"] = [{"cookie": []}, {"browser": []}, {"account": []}, {}]
        item[o["method"]] = operation
    return {
        "openapi": "3.1.0",
        "info": {
            "title": "Wanderlog",
            "version": "2.193",
            "description": (
                "The JSON API behind wanderlog.com's web app (client 2.193, trip schema 2). "
                "Wanderlog does not publish or support this API; it was mapped from the web "
                "client and may change without notice. Every response is HTTP 200 with "
                "`success`; failures carry `errTypes` and `messages`."
            ),
        },
        "servers": [{"url": "https://wanderlog.com"}],
        "tags": [{"name": k, "description": v} for k, v in TAGS.items()],
        "security": [{"cookie": []}, {"browser": []}, {"account": []}],
        "paths": paths,
        "components": {
            "schemas": SCHEMAS,
            "securitySchemes": {
                "cookie": {"type": "apiKey", "in": "cookie", "name": "connect.sid",
                           "description": "The `connect.sid` session cookie from a signed-in browser."},
                "browser": {"type": "http", "scheme": "x-browser-session",
                            "description": "Signs in through a browser window and sends its session cookie."},
                "account": {"type": "http", "scheme": "x-wanderlog-login",
                            "description": "Email and password, or a login token, exchanged for a session."},
            },
        },
    }


if __name__ == "__main__":
    doc = json.loads(json.dumps(build()))  # plain types: no YAML anchors

    class NoAlias(yaml.SafeDumper):
        def ignore_aliases(self, data):
            return True
    out = sys.argv[1]
    with open(out, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("# Wanderlog web API, mapped from the wanderlog.com client (2.193). Hand-maintained.\n")
        yaml.dump(doc, handle, Dumper=NoAlias, sort_keys=False, allow_unicode=True, width=100)
    print(f"{len(OPS)} operations -> {out}")
