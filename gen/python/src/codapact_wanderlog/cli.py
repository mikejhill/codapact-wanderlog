"""Command line interface generated from the command model. Do not edit."""

# ruff: noqa: E501
from __future__ import annotations

import argparse
from collections.abc import Sequence
from typing import Any

from codapact.runtime.cli import (
    CliRuntime,
    compact,
    integer,
    json_present,
    json_value,
)

from .client import Client
from .client import _model as _api_model

RUNTIME = CliRuntime(program='codapact-wanderlog', env_prefix='WANDERLOG', version='0.1.0', distribution='codapact-wanderlog', api_name='Wanderlog', api_version='2.193', model=_api_model, auth_plugin='codapact_wanderlog._account:provider', auth_config={'account': {'check': 'get_current_user', 'docs': "Email and password for accounts that have one. Accounts that sign in with Google, Apple or Facebook use a login token instead: on wanderlog.com, signed in, run fetch('/api/user/loginToken',{method:'POST'}).then(r=>r.json()).then(j=>j.data) in the browser console and paste the result as login_token.", 'fields': {'email': {'optional': True, 'help': 'account email (leave empty when using a login token)'}, 'password': {'secret': True, 'optional': True, 'help': 'account password'}, 'login_token': {'secret': True, 'optional': True, 'help': 'one-time login token instead of email and password'}}}, 'browser': {'check': 'get_current_user', 'docs': 'Signs in through a browser window (any sign-in method) and saves the session cookie, which Wanderlog keeps valid for about a year.', 'browser': {'login_url': '{base_url}/login', 'cookies': ['connect.sid'], 'signin_hosts': ['accounts.google.com', 'appleid.apple.com', 'www.facebook.com'], 'password_entry': 'person'}}, 'cookie': {'check': 'get_current_user', 'docs': 'The value of the connect.sid cookie from a signed-in browser (DevTools > Application > Cookies > wanderlog.com). Set WANDERLOG_COOKIE or pipe it to auth login --with-token.'}}, extensions=('codapact_wanderlog._envelope:extension',), skill='codapact_wanderlog', mcp={'instructions': "Trip tools take the trip's key, which trips_list returns. A key gives access to the trip on its own, so treat it like a password."})
RAW = argparse.RawDescriptionHelpFormatter



def _run_account__get_current_user(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.get_current_user(**kwargs)


def _run_account__create_login_token(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.create_login_token(**kwargs)


def _run_account__list_linked_emails(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.list_linked_emails(**kwargs)


def _run_account__get_notification_settings(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.get_notification_settings(**kwargs)


def _run_account__update_notification_settings(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'notification_settings': args.p_notification_settings})
    return client.account.update_notification_settings(**kwargs)


def _run_account__is_username_taken(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_username', 'USERNAME (or --username)')
    kwargs = compact({'username': getattr(args, 'p_username', None)})
    return client.account.is_username_taken(**kwargs)


def _run_account__get_session_preferences(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.get_session_preferences(**kwargs)


def _run_account__get_global_config(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.account.get_global_config(**kwargs)


def _run_assistant__get_chat(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'trip_plan_id': args.p_trip_plan_id})
    return client.assistant.get_chat(**kwargs)


def _run_comments__list(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None)})
    return client.comments.list(**kwargs)


def _run_comments__add(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'text': args.p_text, 'parent_id': args.p_parent_id})
    return client.comments.add(**kwargs)


def _run_comments__edit(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_comment_id', 'COMMENT_ID (or --comment-id)')
    kwargs = compact({'comment_id': getattr(args, 'p_comment_id', None), 'text': args.p_text})
    return client.comments.edit(**kwargs)


def _run_comments__delete(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_comment_id', 'COMMENT_ID (or --comment-id)')
    kwargs = compact({'comment_id': getattr(args, 'p_comment_id', None)})
    RUNTIME.confirm(args, 'comments delete')
    return client.comments.delete(**kwargs)


def _run_comments__list_voters(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_comment_id', 'COMMENT_ID (or --comment-id)')
    kwargs = compact({'comment_id': getattr(args, 'p_comment_id', None)})
    return client.comments.list_voters(**kwargs)


def _run_edit__apply_ops(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'ops': args.p_ops})
    return client.edit.apply_ops(**kwargs)


def _run_edit__add_places(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    RUNTIME.require(args, 'p_section_id', 'SECTION_ID (or --section-id)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'section_id': getattr(args, 'p_section_id', None), 'places': args.p_places, 'duplicate_place_action': args.p_duplicate_place_action})
    return client.edit.add_places(**kwargs)


def _run_edit__remove_places(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    RUNTIME.require(args, 'p_section_id', 'SECTION_ID (or --section-id)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'section_id': getattr(args, 'p_section_id', None), 'place_ids': args.p_place_ids})
    RUNTIME.confirm(args, 'edit remove-places')
    return client.edit.remove_places(**kwargs)


def _run_edit__add_checklist_section(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'trip_plan_id': args.p_trip_plan_id, 'items': args.p_items})
    return client.edit.add_checklist_section(**kwargs)


def _run_edit__autofill_day(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'trip_plan_id': args.p_trip_plan_id, 'section_date': args.p_section_date, 'geo_id': args.p_geo_id, 'language': args.p_language})
    return client.edit.autofill_day(**kwargs)


def _run_flights__list_airlines(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.flights.list_airlines(**kwargs)


def _run_flights__search_airports(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_query', 'QUERY (or --query)')
    kwargs = compact({'query': getattr(args, 'p_query', None)})
    return client.flights.search_airports(**kwargs)


def _run_geo__autocomplete(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_query', 'QUERY (or --query)')
    kwargs = compact({'query': getattr(args, 'p_query', None)})
    return client.geo.autocomplete(**kwargs)


def _run_geo__search(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_query', 'QUERY (or --query)')
    kwargs = compact({'query': getattr(args, 'p_query', None)})
    return client.geo.search(**kwargs)


def _run_geo__get(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_geo_id', 'GEO_ID (or --geo-id)')
    kwargs = compact({'geo_id': getattr(args, 'p_geo_id', None)})
    return client.geo.get(**kwargs)


def _run_geo__get_details(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_geo_id', 'GEO_ID (or --geo-id)')
    kwargs = compact({'geo_id': getattr(args, 'p_geo_id', None)})
    return client.geo.get_details(**kwargs)


def _run_geo__get_explore_page(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_geo_id', 'GEO_ID (or --geo-id)')
    kwargs = compact({'geo_id': getattr(args, 'p_geo_id', None)})
    return client.geo.get_explore_page(**kwargs)


def _run_geo__get_trip_planner_page(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_geo_id', 'GEO_ID (or --geo-id)')
    kwargs = compact({'geo_id': getattr(args, 'p_geo_id', None)})
    return client.geo.get_trip_planner_page(**kwargs)


def _run_geo__list_itineraries(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_geo_id', 'GEO_ID (or --geo-id)')
    kwargs = compact({'geo_id': getattr(args, 'p_geo_id', None)})
    return client.geo.list_itineraries(**kwargs)


def _run_geo__list_countries(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.geo.list_countries(**kwargs)


def _run_geo__list_with_guides(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.geo.list_with_guides(**kwargs)


def _run_geo__find_country_for_ip(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.geo.find_country_for_ip(**kwargs)


def _run_guides__browse(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.guides.browse(**kwargs)


def _run_guides__list_for_destination(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_geo_id', 'GEO_ID (or --geo-id)')
    kwargs = compact({'geo_id': getattr(args, 'p_geo_id', None)})
    return client.guides.list_for_destination(**kwargs)


def _run_guides__featured(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.guides.featured(**kwargs)


def _run_notifications__list(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'offset': args.p_offset})
    return client.notifications.list(**kwargs)


def _run_notifications__mark_read(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'notification_ids': args.p_notification_ids})
    return client.notifications.mark_read(**kwargs)


def _run_places__autocomplete(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'request': args.p_request})
    return client.places.autocomplete(**kwargs)


def _run_places__get_details(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'place_id': args.p_place_id, 'language': args.p_language})
    return client.places.get_details(**kwargs)


def _run_places__get_card(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'place_id': args.p_place_id, 'language': args.p_language})
    return client.places.get_card(**kwargs)


def _run_places__get_metadata(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'place_ids': args.p_place_ids, 'list_id': args.p_list_id, 'list_type': args.p_list_type, 'ensure_place_details_are_fresh': args.p_ensure_place_details_are_fresh, 'include_needs_booking': args.p_include_needs_booking})
    return client.places.get_metadata(**kwargs)


def _run_places__get(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_place_id', 'PLACE_ID (or --place-id)')
    kwargs = compact({'place_id': getattr(args, 'p_place_id', None)})
    return client.places.get(**kwargs)


def _run_places__get_snippets(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_place_id', 'PLACE_ID (or --place-id)')
    kwargs = compact({'place_id': getattr(args, 'p_place_id', None)})
    return client.places.get_snippets(**kwargs)


def _run_places__get_photos(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_place_id', 'PLACE_ID (or --place-id)')
    kwargs = compact({'place_id': getattr(args, 'p_place_id', None), 'place': args.p_place})
    return client.places.get_photos(**kwargs)


def _run_places__recommend(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'trip_plan_id': args.p_trip_plan_id, 'geo_id': args.p_geo_id, 'input': args.p_input, 'excluding_place_ids': args.p_excluding_place_ids})
    return client.places.recommend(**kwargs)


def _run_profiles__get_my(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.profiles.get_my(**kwargs)


def _run_profiles__get(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_username', 'USERNAME (or --username)')
    kwargs = compact({'username': getattr(args, 'p_username', None)})
    return client.profiles.get(**kwargs)


def _run_sharing__list_invites(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None)})
    return client.sharing.list_invites(**kwargs)


def _run_sharing__invite(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'invitees': args.p_invitees, 'message': args.p_message})
    return client.sharing.invite(**kwargs)


def _run_sharing__add_collaborator(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'user_id': args.p_user_id})
    return client.sharing.add_collaborator(**kwargs)


def _run_sharing__remove_collaborator(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'user_id': args.p_user_id})
    RUNTIME.confirm(args, 'sharing remove-collaborator')
    return client.sharing.remove_collaborator(**kwargs)


def _run_sharing__create_share_key(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'permissions': args.p_permissions})
    return client.sharing.create_share_key(**kwargs)


def _run_subscription__get_info(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.subscription.get_info(**kwargs)


def _run_subscription__get_discount_info(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.subscription.get_discount_info(**kwargs)


def _run_subscription__get_latest_price(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.subscription.get_latest_price(**kwargs)


def _run_trash__restore(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'keys': args.p_keys})
    return client.trash.restore(**kwargs)


def _run_trash__purge(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'keys': args.p_keys})
    RUNTIME.confirm(args, 'trash purge')
    return client.trash.purge(**kwargs)


def _run_trips__list(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.trips.list(**kwargs)


def _run_trips__create(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'geo_ids': args.p_geo_ids, 'type_': args.p_type, 'title': args.p_title, 'start_date': args.p_start_date, 'end_date': args.p_end_date, 'privacy': args.p_privacy, 'is_map_embed': args.p_is_map_embed, 'initial_maps_place_ids': args.p_initial_maps_place_ids, 'initial_sections': args.p_initial_sections, 'initial_email_id': args.p_initial_email_id, 'autogenerate_itinerary_options': args.p_autogenerate_itinerary_options, 'language': args.p_language})
    return client.trips.create(**kwargs)


def _run_trips__get_home(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.trips.get_home(**kwargs)


def _run_trips__list_recently_viewed(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'offset': args.p_offset})
    return client.trips.list_recently_viewed(**kwargs)


def _run_trips__get_feed(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.trips.get_feed(**kwargs)


def _run_trips__get_most_recently_edited(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.trips.get_most_recently_edited(**kwargs)


def _run_trips__list_friends(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.trips.list_friends(**kwargs)


def _run_trips__get(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'client_schema_version': args.p_client_schema_version, 'register_view': args.p_register_view})
    return client.trips.get(**kwargs)


def _run_trips__delete(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None)})
    RUNTIME.confirm(args, 'trips delete')
    return client.trips.delete(**kwargs)


def _run_trips__list_places(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None)})
    return client.trips.list_places(**kwargs)


def _run_trips__list_sections(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None)})
    return client.trips.list_sections(**kwargs)


def _run_trips__list_images(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None)})
    return client.trips.list_images(**kwargs)


def _run_trips__list_forwarded_emails(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None)})
    return client.trips.list_forwarded_emails(**kwargs)


def _run_trips__export_expenses(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None)})
    return client.trips.export_expenses(**kwargs)


def _run_trips__is_update_required(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'client_schema_version': args.p_client_schema_version})
    return client.trips.is_update_required(**kwargs)


def _run_trips__get_distinction(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None)})
    return client.trips.get_distinction(**kwargs)


def _run_trips__update_view_settings(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'web_collapsed_sections': args.p_web_collapsed_sections, 'mobile_collapsed_sections': args.p_mobile_collapsed_sections, 'last_currency_code': args.p_last_currency_code})
    return client.trips.update_view_settings(**kwargs)


def _run_trips__register_view(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None)})
    return client.trips.register_view(**kwargs)


def _run_trips__like(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'liked': args.p_liked})
    return client.trips.like(**kwargs)


def _run_trips__get_likes(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'keys': args.p_keys})
    return client.trips.get_likes(**kwargs)


def _run_trips__create_guide_from(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    kwargs = compact({'key': getattr(args, 'p_key', None)})
    return client.trips.create_guide_from(**kwargs)


def _run_trips__set_destination(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_key', 'KEY (or --key)')
    RUNTIME.require(args, 'p_geo_id', 'GEO_ID (or --geo-id)')
    kwargs = compact({'key': getattr(args, 'p_key', None), 'geo_id': getattr(args, 'p_geo_id', None)})
    return client.trips.set_destination(**kwargs)


def _run_trips__get_journal(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_journal_key', 'JOURNAL_KEY (or --journal-key)')
    kwargs = compact({'journal_key': getattr(args, 'p_journal_key', None)})
    return client.trips.get_journal(**kwargs)


def _run_users__search(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_query', 'QUERY (or --query)')
    kwargs = compact({'query': getattr(args, 'p_query', None)})
    return client.users.search(**kwargs)


def _run_users__get_leaderboard(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.users.get_leaderboard(**kwargs)


def _run_users__list_follows(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_user_id', 'USER_ID (or --user-id)')
    kwargs = compact({'user_id': getattr(args, 'p_user_id', None)})
    return client.users.list_follows(**kwargs)


def _run_users__get_following_state(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'user_ids': args.p_user_ids})
    return client.users.get_following_state(**kwargs)


def _run_users__list_followed_who_visited(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_geo_id', 'GEO_ID (or --geo-id)')
    kwargs = compact({'geo_id': getattr(args, 'p_geo_id', None)})
    return client.users.list_followed_who_visited(**kwargs)


def _run_users__set_following(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'user_ids_to_follow': args.p_user_ids_to_follow, 'following': args.p_following})
    return client.users.set_following(**kwargs)

def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    common = argparse.ArgumentParser(add_help=False)
    RUNTIME.add_global_options(common, hidden=True)
    common_query = argparse.ArgumentParser(add_help=False)
    RUNTIME.add_global_options(common_query, hidden=True, shadow=('query',))
    parser = RUNTIME.parser(
        description="The JSON API behind wanderlog.com's web app (client 2.193, trip schema 2).\nWanderlog does not publish or support this API; it was mapped from the web\nclient and may change without notice. Every response is HTTP 200 with\n`success`; failures carry `errTypes` and `messages`.",
        epilog="credentials:\n  cookie: set WANDERLOG_COOKIE, WANDERLOG_COOKIE_COMMAND, or run 'codapact-wanderlog auth login'\n  browser: run 'codapact-wanderlog auth login --scheme browser'\n  account: set WANDERLOG_ACCOUNT_EMAIL, WANDERLOG_ACCOUNT_PASSWORD, WANDERLOG_ACCOUNT_LOGIN_TOKEN, or run 'codapact-wanderlog auth login' (for the built-in auth plugin, if it supports it)",
        examples=['codapact-wanderlog account is-username-taken USERNAME'],
    )
    commands = parser.add_subparsers(dest="command", metavar="COMMAND", required=True)
    g_account = commands.add_parser('account', help='create-login-token, get-current-user, get-global-config, … (8 commands)', description="Run 'codapact-wanderlog account COMMAND --help' for a command's options and examples.")
    g_account_commands = g_account.add_subparsers(dest="g_account", metavar="COMMAND", required=True)
    c = g_account_commands.add_parser('get-current-user', parents=[common], help='The signed-in account', description='`user` is null when the session is not signed in (the CLI reports that as an\nauth error).', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog account get-current-user']), formatter_class=RAW)
    c.set_defaults(handler=_run_account__get_current_user, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_current_user'})
    c = g_account_commands.add_parser('create-login-token', parents=[common], help='Create a one-time login token for another device', description='Exchanging the token signs another client in as you (`auth login --scheme\naccount --field ...`). Treat it as a password.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog account create-login-token', 'codapact-wanderlog account create-login-token --dry-run']), formatter_class=RAW)
    c.set_defaults(handler=_run_account__create_login_token, flags={}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'create_login_token'})
    c = g_account_commands.add_parser('list-linked-emails', parents=[common], help='Mailboxes linked for forwarding reservations', description='Mailboxes linked for forwarding reservations', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog account list-linked-emails']), formatter_class=RAW)
    c.set_defaults(handler=_run_account__list_linked_emails, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_linked_emails'})
    c = g_account_commands.add_parser('get-notification-settings', parents=[common], help='Notification settings', description='Notification settings', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog account get-notification-settings']), formatter_class=RAW)
    c.set_defaults(handler=_run_account__get_notification_settings, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_notification_settings'})
    c = g_account_commands.add_parser('update-notification-settings', parents=[common], help='Change notification settings', description='Change notification settings', usage='%(prog)s --notification-settings @notification-settings.json [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog account update-notification-settings --notification-settings @notification-settings.json', 'codapact-wanderlog account update-notification-settings --notification-settings @notification-settings.json --dry-run']), formatter_class=RAW)
    c.add_argument('--notification-settings', dest='p_notification_settings', type=json_present, metavar="JSON", required=True)
    c.set_defaults(handler=_run_account__update_notification_settings, flags={'body.notification_settings': '--notification-settings'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'update_notification_settings'})
    c = g_account_commands.add_parser('is-username-taken', parents=[common], help='Whether a username is taken', description='Whether a username is taken', usage='%(prog)s USERNAME [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog account is-username-taken USERNAME']), formatter_class=RAW)
    c.add_argument('p_username', metavar='USERNAME', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--username', dest='p_username', default=argparse.SUPPRESS, metavar='USERNAME', help='same as USERNAME')
    c.set_defaults(handler=_run_account__is_username_taken, flags={'username': '--username'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'is_username_taken'})
    c = g_account_commands.add_parser('get-session-preferences', parents=[common], help='Units, date, time and currency preferences', description='Units, date, time and currency preferences', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog account get-session-preferences']), formatter_class=RAW)
    c.set_defaults(handler=_run_account__get_session_preferences, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_session_preferences'})
    c = g_account_commands.add_parser('get-global-config', parents=[common], help='Site-wide feature flags', description='Site-wide feature flags', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog account get-global-config']), formatter_class=RAW)
    c.set_defaults(handler=_run_account__get_global_config, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_global_config'})
    g_assistant = commands.add_parser('assistant', help='get-chat', description="Run 'codapact-wanderlog assistant COMMAND --help' for a command's options and examples.")
    g_assistant_commands = g_assistant.add_subparsers(dest="g_assistant", metavar="COMMAND", required=True)
    c = g_assistant_commands.add_parser('get-chat', parents=[common], help="The AI trip assistant's active chat for a trip", description="The AI trip assistant's active chat for a trip", usage='%(prog)s --trip-plan-id TRIP_PLAN_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog assistant get-chat --trip-plan-id TRIP_PLAN_ID']), formatter_class=RAW)
    c.add_argument('--trip-plan-id', dest='p_trip_plan_id', type=integer, metavar='TRIP_PLAN_ID', required=True, help='Numeric trip id (`id` in `trips list`)')
    c.set_defaults(handler=_run_assistant__get_chat, flags={'trip_plan_id': '--trip-plan-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_assistant_chat'})
    g_comments = commands.add_parser('comments', help='add, delete, edit, … (5 commands)', description="Run 'codapact-wanderlog comments COMMAND --help' for a command's options and examples.")
    g_comments_commands = g_comments.add_subparsers(dest="g_comments", metavar="COMMAND", required=True)
    c = g_comments_commands.add_parser('list', parents=[common], help='Comments on a trip or guide', description='Comments on a trip or guide', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog comments list KEY']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.set_defaults(handler=_run_comments__list, flags={'key': '--key'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_comments'})
    c = g_comments_commands.add_parser('add', parents=[common], help='Comment on a trip or guide', description='Comment on a trip or guide', usage='%(prog)s KEY --text TEXT [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog comments add KEY --text TEXT', 'codapact-wanderlog comments add KEY --text TEXT --dry-run']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--text', dest='p_text', metavar='TEXT', required=True)
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--parent-id', dest='p_parent_id', type=integer, metavar='PARENT_ID')
    RUNTIME.add_clear_option(c, g, '--clear-parent-id', 'p_parent_id', '--parent-id')
    c.set_defaults(handler=_run_comments__add, flags={'key': '--key', 'body.text': '--text', 'body.parent_id': '--parent-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'add_comment'})
    c = g_comments_commands.add_parser('edit', parents=[common], help='Edit your comment', description='Edit your comment', usage='%(prog)s COMMENT_ID --text TEXT [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog comments edit COMMENT_ID --text TEXT', 'codapact-wanderlog comments edit COMMENT_ID --text TEXT --dry-run']), formatter_class=RAW)
    c.add_argument('p_comment_id', metavar='COMMENT_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--comment-id', dest='p_comment_id', default=argparse.SUPPRESS, type=integer, metavar='COMMENT_ID', help='same as COMMENT_ID')
    c.add_argument('--text', dest='p_text', metavar='TEXT', required=True)
    c.set_defaults(handler=_run_comments__edit, flags={'comment_id': '--comment-id', 'body.text': '--text'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'edit_comment'})
    c = g_comments_commands.add_parser('delete', parents=[common], help='Delete your comment', description='Delete your comment', usage='%(prog)s COMMENT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog comments delete COMMENT_ID --dry-run', 'codapact-wanderlog comments delete COMMENT_ID --yes']), formatter_class=RAW)
    c.add_argument('p_comment_id', metavar='COMMENT_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--comment-id', dest='p_comment_id', default=argparse.SUPPRESS, type=integer, metavar='COMMENT_ID', help='same as COMMENT_ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_comments__delete, flags={'comment_id': '--comment-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'delete_comment'})
    c = g_comments_commands.add_parser('list-voters', parents=[common], help='Who voted on a comment', description='Who voted on a comment', usage='%(prog)s COMMENT_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog comments list-voters COMMENT_ID']), formatter_class=RAW)
    c.add_argument('p_comment_id', metavar='COMMENT_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--comment-id', dest='p_comment_id', default=argparse.SUPPRESS, type=integer, metavar='COMMENT_ID', help='same as COMMENT_ID')
    c.set_defaults(handler=_run_comments__list_voters, flags={'comment_id': '--comment-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_comment_voters'})
    g_edit = commands.add_parser('edit', help='add-checklist-section, add-places, apply-ops, … (5 commands)', description="Run 'codapact-wanderlog edit COMMAND --help' for a command's options and examples.")
    g_edit_commands = g_edit.add_subparsers(dest="g_edit", metavar="COMMAND", required=True)
    c = g_edit_commands.add_parser('apply-ops', parents=[common], help='Apply json0 operations to a trip document', description='The server applies the ops to the latest version of the trip and pushes them\nto open browser tabs. Paths are positional: run `trips get` right before\nwriting so indexes are current. Examples: rename\n`[{"p":["title"],"t":"text0","o":[{"p":0,"i":"Day 1 "}]}]`; move a block\n`[{"p":["itinerary","sections",1,"blocks",3],"lm":0}]`.', usage='%(prog)s KEY --ops @ops.json [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog edit apply-ops KEY --ops @ops.json', 'codapact-wanderlog edit apply-ops KEY --ops @ops.json --dry-run']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--ops', dest='p_ops', type=json_present, metavar="JSON", required=True, help='JSON array of objects with p*, li, ld, lm, oi, od, na, t, o (* required). Schema: codapact-wanderlog describe edit apply-ops')
    c.set_defaults(handler=_run_edit__apply_ops, flags={'key': '--key', 'body.ops': '--ops'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'apply_ops'})
    c = g_edit_commands.add_parser('add-places', parents=[common], help='Add places to a section', description='`place` is the `data` of `places details` for a Google place id; `text` is an\noptional Quill delta note.', usage='%(prog)s KEY SECTION_ID --places @places.json [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog edit add-places KEY SECTION_ID --places @places.json', 'codapact-wanderlog edit add-places KEY SECTION_ID --places @places.json --dry-run']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('p_section_id', metavar='SECTION_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--section-id', dest='p_section_id', default=argparse.SUPPRESS, type=integer, metavar='SECTION_ID', help='same as SECTION_ID')
    c.add_argument('--places', dest='p_places', type=json_present, metavar="JSON", required=True, help='JSON array of objects with place*, text (* required). Schema: codapact-wanderlog describe edit add-places')
    c.add_argument('--duplicate-place-action', dest='p_duplicate_place_action', choices=['skip', 'add'], help='(default: skip)')
    c.set_defaults(handler=_run_edit__add_places, flags={'key': '--key', 'section_id': '--section-id', 'body.places': '--places', 'body.duplicate_place_action': '--duplicate-place-action'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'add_places'})
    c = g_edit_commands.add_parser('remove-places', parents=[common], help='Remove places from a section', description='Remove places from a section', usage='%(prog)s KEY SECTION_ID --place-ids PLACE_IDS [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog edit remove-places KEY SECTION_ID --place-ids PLACE_IDS --dry-run', 'codapact-wanderlog edit remove-places KEY SECTION_ID --place-ids PLACE_IDS --yes']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('p_section_id', metavar='SECTION_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--section-id', dest='p_section_id', default=argparse.SUPPRESS, type=integer, metavar='SECTION_ID', help='same as SECTION_ID')
    c.add_argument('--place-ids', dest='p_place_ids', action="append", metavar='PLACE_IDS', required=True)
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_edit__remove_places, flags={'key': '--key', 'section_id': '--section-id', 'body.place_ids': '--place-ids'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'remove_places'})
    c = g_edit_commands.add_parser('add-checklist-section', parents=[common], help='Add a checklist section to a trip', description='Add a checklist section to a trip', usage='%(prog)s --trip-plan-id TRIP_PLAN_ID --items ITEMS [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog edit add-checklist-section --trip-plan-id TRIP_PLAN_ID --items ITEMS', 'codapact-wanderlog edit add-checklist-section --trip-plan-id TRIP_PLAN_ID --items ITEMS --dry-run']), formatter_class=RAW)
    c.add_argument('--trip-plan-id', dest='p_trip_plan_id', type=integer, metavar='TRIP_PLAN_ID', required=True)
    c.add_argument('--items', dest='p_items', action="append", metavar='ITEMS', required=True)
    c.set_defaults(handler=_run_edit__add_checklist_section, flags={'body.trip_plan_id': '--trip-plan-id', 'body.items': '--items'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'add_checklist_section'})
    c = g_edit_commands.add_parser('autofill-day', parents=[common], help='Fill a day with suggested places', description='Fill a day with suggested places', usage='%(prog)s --trip-plan-id TRIP_PLAN_ID --section-date SECTION_DATE --geo-id GEO_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog edit autofill-day --trip-plan-id TRIP_PLAN_ID --section-date SECTION_DATE --geo-id GEO_ID', 'codapact-wanderlog edit autofill-day --trip-plan-id TRIP_PLAN_ID --section-date SECTION_DATE --geo-id GEO_ID --dry-run']), formatter_class=RAW)
    c.add_argument('--trip-plan-id', dest='p_trip_plan_id', type=integer, metavar='TRIP_PLAN_ID', required=True)
    c.add_argument('--section-date', dest='p_section_date', metavar='SECTION_DATE', required=True)
    c.add_argument('--geo-id', dest='p_geo_id', type=integer, metavar='GEO_ID', required=True)
    c.add_argument('--language', dest='p_language', metavar='LANGUAGE', help='(default: en)')
    c.set_defaults(handler=_run_edit__autofill_day, flags={'body.trip_plan_id': '--trip-plan-id', 'body.section_date': '--section-date', 'body.geo_id': '--geo-id', 'body.language': '--language'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'autofill_day'})
    g_flights = commands.add_parser('flights', help='list-airlines, search-airports', description="Run 'codapact-wanderlog flights COMMAND --help' for a command's options and examples.")
    g_flights_commands = g_flights.add_subparsers(dest="g_flights", metavar="COMMAND", required=True)
    c = g_flights_commands.add_parser('list-airlines', parents=[common], help='All airlines (IATA/ICAO codes)', description='All airlines (IATA/ICAO codes)', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog flights list-airlines']), formatter_class=RAW)
    c.set_defaults(handler=_run_flights__list_airlines, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_airlines'})
    c = g_flights_commands.add_parser('search-airports', parents=[common_query], help='Find airports by code, name or city', description='Find airports by code, name or city', usage='%(prog)s QUERY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog flights search-airports QUERY'], ('query',)), formatter_class=RAW)
    c.add_argument('p_query', metavar='QUERY', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--query', dest='p_query', default=argparse.SUPPRESS, metavar='QUERY', help='same as QUERY')
    c.set_defaults(handler=_run_flights__search_airports, flags={'query': '--query'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'search_airports', 'shadows': ['query']})
    g_geo = commands.add_parser('geo', help='autocomplete, find-country-for-ip, get, … (10 commands)', description="Run 'codapact-wanderlog geo COMMAND --help' for a command's options and examples.")
    g_geo_commands = g_geo.add_subparsers(dest="g_geo", metavar="COMMAND", required=True)
    c = g_geo_commands.add_parser('autocomplete', parents=[common_query], help='Find destinations by name', description='Find destinations by name', usage='%(prog)s QUERY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog geo autocomplete QUERY'], ('query',)), formatter_class=RAW)
    c.add_argument('p_query', metavar='QUERY', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--query', dest='p_query', default=argparse.SUPPRESS, metavar='QUERY', help='same as QUERY')
    c.set_defaults(handler=_run_geo__autocomplete, flags={'query': '--query'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'autocomplete', 'shadows': ['query']})
    c = g_geo_commands.add_parser('search', parents=[common_query], help='Find destinations and users (site search)', description='Find destinations and users (site search)', usage='%(prog)s QUERY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog geo search QUERY'], ('query',)), formatter_class=RAW)
    c.add_argument('p_query', metavar='QUERY', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--query', dest='p_query', default=argparse.SUPPRESS, metavar='QUERY', help='same as QUERY')
    c.set_defaults(handler=_run_geo__search, flags={'query': '--query'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'search', 'shadows': ['query']})
    c = g_geo_commands.add_parser('get', parents=[common], help="A destination's basic record", description="A destination's basic record", usage='%(prog)s GEO_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog geo get GEO_ID']), formatter_class=RAW)
    c.add_argument('p_geo_id', metavar='GEO_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--geo-id', dest='p_geo_id', default=argparse.SUPPRESS, type=integer, metavar='GEO_ID', help='same as GEO_ID')
    c.set_defaults(handler=_run_geo__get, flags={'geo_id': '--geo-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_geo'})
    c = g_geo_commands.add_parser('get-details', parents=[common], help='A destination with client fields', description='A destination with client fields', usage='%(prog)s GEO_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog geo get-details GEO_ID']), formatter_class=RAW)
    c.add_argument('p_geo_id', metavar='GEO_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--geo-id', dest='p_geo_id', default=argparse.SUPPRESS, type=integer, metavar='GEO_ID', help='same as GEO_ID')
    c.set_defaults(handler=_run_geo__get_details, flags={'geo_id': '--geo-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_geo_details'})
    c = g_geo_commands.add_parser('get-explore-page', parents=[common], help='Explore page: nearby places, lists, categories', description='Explore page: nearby places, lists, categories', usage='%(prog)s GEO_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog geo get-explore-page GEO_ID']), formatter_class=RAW)
    c.add_argument('p_geo_id', metavar='GEO_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--geo-id', dest='p_geo_id', default=argparse.SUPPRESS, type=integer, metavar='GEO_ID', help='same as GEO_ID')
    c.set_defaults(handler=_run_geo__get_explore_page, flags={'geo_id': '--geo-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_explore_page'})
    c = g_geo_commands.add_parser('get-trip-planner-page', parents=[common], help='Top places for planning a trip to a destination', description='Top places for planning a trip to a destination', usage='%(prog)s GEO_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog geo get-trip-planner-page GEO_ID']), formatter_class=RAW)
    c.add_argument('p_geo_id', metavar='GEO_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--geo-id', dest='p_geo_id', default=argparse.SUPPRESS, type=integer, metavar='GEO_ID', help='same as GEO_ID')
    c.set_defaults(handler=_run_geo__get_trip_planner_page, flags={'geo_id': '--geo-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_trip_planner_page'})
    c = g_geo_commands.add_parser('list-itineraries', parents=[common], help='Sample itineraries for a destination', description='Sample itineraries for a destination', usage='%(prog)s GEO_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog geo list-itineraries GEO_ID']), formatter_class=RAW)
    c.add_argument('p_geo_id', metavar='GEO_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--geo-id', dest='p_geo_id', default=argparse.SUPPRESS, type=integer, metavar='GEO_ID', help='same as GEO_ID')
    c.set_defaults(handler=_run_geo__list_itineraries, flags={'geo_id': '--geo-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_itineraries'})
    c = g_geo_commands.add_parser('list-countries', parents=[common], help='All countries', description='All countries', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog geo list-countries']), formatter_class=RAW)
    c.set_defaults(handler=_run_geo__list_countries, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_countries'})
    c = g_geo_commands.add_parser('list-with-guides', parents=[common], help='Destinations that have good guides', description='Destinations that have good guides', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog geo list-with-guides']), formatter_class=RAW)
    c.set_defaults(handler=_run_geo__list_with_guides, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_with_guides'})
    c = g_geo_commands.add_parser('find-country-for-ip', parents=[common], help='The country of your IP address', description='The country of your IP address', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog geo find-country-for-ip']), formatter_class=RAW)
    c.set_defaults(handler=_run_geo__find_country_for_ip, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'find_country_for_ip'})
    g_guides = commands.add_parser('guides', help='browse, featured, list-for-destination', description="Run 'codapact-wanderlog guides COMMAND --help' for a command's options and examples.")
    g_guides_commands = g_guides.add_subparsers(dest="g_guides", metavar="COMMAND", required=True)
    c = g_guides_commands.add_parser('browse', parents=[common], help='Popular guides and guide counts by destination', description='Popular guides and guide counts by destination', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog guides browse']), formatter_class=RAW)
    c.set_defaults(handler=_run_guides__browse, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'browse_guides'})
    c = g_guides_commands.add_parser('list-for-destination', parents=[common], help='Guides for a destination and nearby ones', description='Guides for a destination and nearby ones', usage='%(prog)s GEO_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog guides list-for-destination GEO_ID']), formatter_class=RAW)
    c.add_argument('p_geo_id', metavar='GEO_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--geo-id', dest='p_geo_id', default=argparse.SUPPRESS, type=integer, metavar='GEO_ID', help='same as GEO_ID')
    c.set_defaults(handler=_run_guides__list_for_destination, flags={'geo_id': '--geo-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_guides_for_destination'})
    c = g_guides_commands.add_parser('featured', parents=[common], help='Featured guides', description='Featured guides', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog guides featured']), formatter_class=RAW)
    c.set_defaults(handler=_run_guides__featured, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'featured'})
    g_notifications = commands.add_parser('notifications', help='list, mark-read', description="Run 'codapact-wanderlog notifications COMMAND --help' for a command's options and examples.")
    g_notifications_commands = g_notifications.add_subparsers(dest="g_notifications", metavar="COMMAND", required=True)
    c = g_notifications_commands.add_parser('list', parents=[common], help='Your notifications, newest first', description='Your notifications, newest first', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog notifications list']), formatter_class=RAW)
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='`nextOffset` from the previous page')
    c.set_defaults(handler=_run_notifications__list, flags={'offset': '--offset'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_notifications'})
    c = g_notifications_commands.add_parser('mark-read', parents=[common], help='Mark notifications read', description='Mark notifications read', usage='%(prog)s --notification-ids NOTIFICATION_IDS [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog notifications mark-read --notification-ids NOTIFICATION_IDS', 'codapact-wanderlog notifications mark-read --notification-ids NOTIFICATION_IDS --dry-run']), formatter_class=RAW)
    c.add_argument('--notification-ids', dest='p_notification_ids', action="append", type=integer, metavar='NOTIFICATION_IDS', required=True)
    c.set_defaults(handler=_run_notifications__mark_read, flags={'body.notification_ids': '--notification-ids'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'mark_notifications_read'})
    g_places = commands.add_parser('places', help='autocomplete, get, get-card, … (8 commands)', description="Run 'codapact-wanderlog places COMMAND --help' for a command's options and examples.")
    g_places_commands = g_places.add_subparsers(dest="g_places", metavar="COMMAND", required=True)
    c = g_places_commands.add_parser('autocomplete', parents=[common], help='Search places by name near a point', description='Results carry `place_id`; get the full record with `places details`.\n`location` and `radius` are required.', usage='%(prog)s --request @request.json [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog places autocomplete --request @request.json']), formatter_class=RAW)
    c.add_argument('--request', dest='p_request', type=json_present, metavar="JSON", required=True, help='JSON: {"input": "louvre", "sessiontoken": "<uuid>", "location": {"latitude": 48.86, "longitude": 2.35}, "radius": 50000, "language": "en"}')
    c.set_defaults(handler=_run_places__autocomplete, flags={'request': '--request'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'autocomplete_places'})
    c = g_places_commands.add_parser('get-details', parents=[common], help='Google place details by place id', description='Google place details by place id', usage='%(prog)s --place-id PLACE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog places get-details --place-id PLACE_ID']), formatter_class=RAW)
    c.add_argument('--place-id', dest='p_place_id', metavar='PLACE_ID', required=True)
    c.add_argument('--language', dest='p_language', metavar='LANGUAGE', help='(default: en)')
    c.set_defaults(handler=_run_places__get_details, flags={'place_id': '--place-id', 'language': '--language'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_place_details'})
    c = g_places_commands.add_parser('get-card', parents=[common], help="Place details plus Wanderlog's card data", description="Place details plus Wanderlog's card data", usage='%(prog)s --place-id PLACE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog places get-card --place-id PLACE_ID']), formatter_class=RAW)
    c.add_argument('--place-id', dest='p_place_id', metavar='PLACE_ID', required=True)
    c.add_argument('--language', dest='p_language', metavar='LANGUAGE', help='(default: en)')
    c.set_defaults(handler=_run_places__get_card, flags={'place_id': '--place-id', 'language': '--language'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_place_card'})
    c = g_places_commands.add_parser('get-metadata', parents=[common], help='Wanderlog metadata for places in a list', description='Wanderlog metadata for places in a list', usage='%(prog)s --place-ids PLACE_IDS [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog places get-metadata --place-ids PLACE_IDS']), formatter_class=RAW)
    c.add_argument('--place-ids', dest='p_place_ids', metavar='PLACE_IDS', required=True, help='Comma-separated Google place ids')
    c.add_argument('--list-id', dest='p_list_id', metavar='LIST_ID', help='Trip id')
    c.add_argument('--list-type', dest='p_list_type', metavar='LIST_TYPE', help='(default: tripPlan)')
    c.add_argument('--ensure-place-details-are-fresh', dest='p_ensure_place_details_are_fresh', action=argparse.BooleanOptionalAction)
    c.add_argument('--include-needs-booking', dest='p_include_needs_booking', action=argparse.BooleanOptionalAction)
    c.set_defaults(handler=_run_places__get_metadata, flags={'place_ids': '--place-ids', 'list_id': '--list-id', 'list_type': '--list-type', 'ensure_place_details_are_fresh': '--ensure-place-details-are-fresh', 'include_needs_booking': '--include-needs-booking'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_places_metadata'})
    c = g_places_commands.add_parser('get', parents=[common], help='A Wanderlog place page: reviews summary, tips, booking', description='A Wanderlog place page: reviews summary, tips, booking', usage='%(prog)s PLACE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog places get PLACE_ID']), formatter_class=RAW)
    c.add_argument('p_place_id', metavar='PLACE_ID', nargs='?', default=argparse.SUPPRESS, type=integer, help='Wanderlog place id (`id` in place metadata)')
    c.add_argument('--place-id', dest='p_place_id', default=argparse.SUPPRESS, type=integer, metavar='PLACE_ID', help='same as PLACE_ID')
    c.set_defaults(handler=_run_places__get, flags={'place_id': '--place-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_place'})
    c = g_places_commands.add_parser('get-snippets', parents=[common], help='Web snippets about a place', description='Web snippets about a place', usage='%(prog)s PLACE_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog places get-snippets PLACE_ID']), formatter_class=RAW)
    c.add_argument('p_place_id', metavar='PLACE_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--place-id', dest='p_place_id', default=argparse.SUPPRESS, type=integer, metavar='PLACE_ID', help='same as PLACE_ID')
    c.set_defaults(handler=_run_places__get_snippets, flags={'place_id': '--place-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_place_snippets'})
    c = g_places_commands.add_parser('get-photos', parents=[common], help='Photo URLs for a place', description='Photo URLs for a place', usage='%(prog)s PLACE_ID --place @place.json [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog places get-photos PLACE_ID --place @place.json', 'codapact-wanderlog places get-photos PLACE_ID --place @place.json --dry-run']), formatter_class=RAW)
    c.add_argument('p_place_id', metavar='PLACE_ID', nargs='?', default=argparse.SUPPRESS, help='Google place id')
    c.add_argument('--place-id', dest='p_place_id', default=argparse.SUPPRESS, metavar='PLACE_ID', help='same as PLACE_ID')
    c.add_argument('--place', dest='p_place', type=json_present, metavar="JSON", required=True, help='JSON object with name, place_id, geometry, formatted_address, rating, user_ratings_total, website, international_phone_number, opening_hours, types, url, photo_urls. Schema: codapact-wanderlog describe places get-photos')
    c.set_defaults(handler=_run_places__get_photos, flags={'place_id': '--place-id', 'body.place': '--place'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_place_photos'})
    c = g_places_commands.add_parser('recommend', parents=[common], help='Suggested places for a trip', description='Suggested places for a trip', usage='%(prog)s --trip-plan-id TRIP_PLAN_ID --geo-id GEO_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog places recommend --trip-plan-id TRIP_PLAN_ID --geo-id GEO_ID', 'codapact-wanderlog places recommend --trip-plan-id TRIP_PLAN_ID --geo-id GEO_ID --dry-run']), formatter_class=RAW)
    c.add_argument('--trip-plan-id', dest='p_trip_plan_id', type=integer, metavar='TRIP_PLAN_ID', required=True)
    c.add_argument('--geo-id', dest='p_geo_id', type=integer, metavar='GEO_ID', required=True)
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--input', dest='p_input', type=json_value, metavar="JSON", help='JSON object with type, bounds. Schema: codapact-wanderlog describe places recommend')
    RUNTIME.add_clear_option(c, g, '--clear-input', 'p_input', '--input')
    c.add_argument('--excluding-place-ids', dest='p_excluding_place_ids', action="append", metavar='EXCLUDING_PLACE_IDS', help='(default: [])')
    c.set_defaults(handler=_run_places__recommend, flags={'body.trip_plan_id': '--trip-plan-id', 'body.geo_id': '--geo-id', 'body.input': '--input', 'body.excluding_place_ids': '--excluding-place-ids'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'recommend_places'})
    g_profiles = commands.add_parser('profiles', help='get, get-my', description="Run 'codapact-wanderlog profiles COMMAND --help' for a command's options and examples.")
    g_profiles_commands = g_profiles.add_subparsers(dest="g_profiles", metavar="COMMAND", required=True)
    c = g_profiles_commands.add_parser('get-my', parents=[common], help='Your profile, your trips and guides, and the trash', description='`deleted` lists trips in the trash (restore with `trash restore`).', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog profiles get-my']), formatter_class=RAW)
    c.set_defaults(handler=_run_profiles__get_my, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_my_profile'})
    c = g_profiles_commands.add_parser('get', parents=[common], help="A user's public profile and trips", description="A user's public profile and trips", usage='%(prog)s USERNAME [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog profiles get USERNAME']), formatter_class=RAW)
    c.add_argument('p_username', metavar='USERNAME', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--username', dest='p_username', default=argparse.SUPPRESS, metavar='USERNAME', help='same as USERNAME')
    c.set_defaults(handler=_run_profiles__get, flags={'username': '--username'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_profile'})
    g_sharing = commands.add_parser('sharing', help='add-collaborator, create-share-key, invite, … (5 commands)', description="Run 'codapact-wanderlog sharing COMMAND --help' for a command's options and examples.")
    g_sharing_commands = g_sharing.add_subparsers(dest="g_sharing", metavar="COMMAND", required=True)
    c = g_sharing_commands.add_parser('list-invites', parents=[common], help='Pending invitations to a trip', description='Pending invitations to a trip', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog sharing list-invites KEY']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.set_defaults(handler=_run_sharing__list_invites, flags={'key': '--key'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_invites'})
    c = g_sharing_commands.add_parser('invite', parents=[common], help='Invite people to edit a trip', description='Sends invitation emails.', usage='%(prog)s KEY --invitees @invitees.json [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog sharing invite KEY --invitees @invitees.json', 'codapact-wanderlog sharing invite KEY --invitees @invitees.json --dry-run']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--invitees', dest='p_invitees', type=json_present, metavar="JSON", required=True)
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--message', dest='p_message', metavar='MESSAGE')
    RUNTIME.add_clear_option(c, g, '--clear-message', 'p_message', '--message')
    c.set_defaults(handler=_run_sharing__invite, flags={'key': '--key', 'body.invitees': '--invitees', 'body.message': '--message'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'invite'})
    c = g_sharing_commands.add_parser('add-collaborator', parents=[common], help='Add a collaborator by user id', description='Add a collaborator by user id', usage='%(prog)s KEY --user-id USER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog sharing add-collaborator KEY --user-id USER_ID', 'codapact-wanderlog sharing add-collaborator KEY --user-id USER_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--user-id', dest='p_user_id', type=integer, metavar='USER_ID', required=True)
    c.set_defaults(handler=_run_sharing__add_collaborator, flags={'key': '--key', 'body.user_id': '--user-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'add_collaborator'})
    c = g_sharing_commands.add_parser('remove-collaborator', parents=[common], help='Remove a collaborator', description='Remove a collaborator', usage='%(prog)s KEY --user-id USER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog sharing remove-collaborator KEY --user-id USER_ID --dry-run', 'codapact-wanderlog sharing remove-collaborator KEY --user-id USER_ID --yes']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--user-id', dest='p_user_id', type=integer, metavar='USER_ID', required=True)
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_sharing__remove_collaborator, flags={'key': '--key', 'body.user_id': '--user-id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'remove_collaborator'})
    c = g_sharing_commands.add_parser('create-share-key', parents=[common], help='Create a share link key', description='Create a share link key', usage='%(prog)s KEY --permissions PERMISSIONS [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog sharing create-share-key KEY --permissions PERMISSIONS', 'codapact-wanderlog sharing create-share-key KEY --permissions PERMISSIONS --dry-run']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--permissions', dest='p_permissions', metavar='PERMISSIONS', required=True)
    c.set_defaults(handler=_run_sharing__create_share_key, flags={'key': '--key', 'body.permissions': '--permissions'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'create_share_key'})
    g_subscription = commands.add_parser('subscription', help='get-discount-info, get-info, get-latest-price', description="Run 'codapact-wanderlog subscription COMMAND --help' for a command's options and examples.")
    g_subscription_commands = g_subscription.add_subparsers(dest="g_subscription", metavar="COMMAND", required=True)
    c = g_subscription_commands.add_parser('get-info', parents=[common], help='Wanderlog Pro plans and your subscription', description='Wanderlog Pro plans and your subscription', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog subscription get-info']), formatter_class=RAW)
    c.set_defaults(handler=_run_subscription__get_info, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_subscription_info'})
    c = g_subscription_commands.add_parser('get-discount-info', parents=[common], help='Current Pro discount', description='Current Pro discount', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog subscription get-discount-info']), formatter_class=RAW)
    c.set_defaults(handler=_run_subscription__get_discount_info, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_discount_info'})
    c = g_subscription_commands.add_parser('get-latest-price', parents=[common], help='Current Pro price', description='Current Pro price', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog subscription get-latest-price']), formatter_class=RAW)
    c.set_defaults(handler=_run_subscription__get_latest_price, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_latest_subscription_price'})
    g_trash = commands.add_parser('trash', help='purge, restore', description="Run 'codapact-wanderlog trash COMMAND --help' for a command's options and examples.")
    g_trash_commands = g_trash.add_subparsers(dest="g_trash", metavar="COMMAND", required=True)
    c = g_trash_commands.add_parser('restore', parents=[common], help='Restore trips from the trash', description='Trips in the trash are listed under `deleted` in `profiles get-my`.', usage='%(prog)s --keys KEYS [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trash restore --keys KEYS', 'codapact-wanderlog trash restore --keys KEYS --dry-run']), formatter_class=RAW)
    c.add_argument('--keys', dest='p_keys', action="append", metavar='KEYS', required=True)
    c.set_defaults(handler=_run_trash__restore, flags={'body.keys': '--keys'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'restore'})
    c = g_trash_commands.add_parser('purge', parents=[common], help='Permanently delete trips from the trash', description='Cannot be undone.', usage='%(prog)s --keys KEYS [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trash purge --keys KEYS --dry-run', 'codapact-wanderlog trash purge --keys KEYS --yes']), formatter_class=RAW)
    c.add_argument('--keys', dest='p_keys', action="append", metavar='KEYS', required=True)
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_trash__purge, flags={'body.keys': '--keys'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'purge'})
    g_trips = commands.add_parser('trips', help='create, create-guide-from, delete, … (23 commands)', description="Run 'codapact-wanderlog trips COMMAND --help' for a command's options and examples.")
    g_trips_commands = g_trips.add_subparsers(dest="g_trips", metavar="COMMAND", required=True)
    c = g_trips_commands.add_parser('list', parents=[common], help='Your trips (plans and guides you own or edit)', description='Your trips (plans and guides you own or edit)', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips list']), formatter_class=RAW)
    c.set_defaults(handler=_run_trips__list, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_trips'})
    c = g_trips_commands.add_parser('create', parents=[common], help='Create a trip plan', description='Create a trip plan', usage='%(prog)s --geo-ids GEO_IDS [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips create --geo-ids GEO_IDS', 'codapact-wanderlog trips create --geo-ids GEO_IDS --dry-run']), formatter_class=RAW)
    c.add_argument('--geo-ids', dest='p_geo_ids', action="append", type=integer, metavar='GEO_IDS', required=True, help='Destination ids (`geo autocomplete`)')
    c.add_argument('--type', dest='p_type', choices=['plan', 'guide'], help='(default: plan)')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--title', dest='p_title', metavar='TITLE')
    RUNTIME.add_clear_option(c, g, '--clear-title', 'p_title', '--title')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--start-date', dest='p_start_date', metavar='START_DATE', help='YYYY-MM-DD')
    RUNTIME.add_clear_option(c, g, '--clear-start-date', 'p_start_date', '--start-date')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--end-date', dest='p_end_date', metavar='END_DATE', help='YYYY-MM-DD')
    RUNTIME.add_clear_option(c, g, '--clear-end-date', 'p_end_date', '--end-date')
    c.add_argument('--privacy', dest='p_privacy', choices=['public', 'friends', 'private'], help='(default: friends)')
    c.add_argument('--is-map-embed', dest='p_is_map_embed', action=argparse.BooleanOptionalAction, help='(default: False)')
    c.add_argument('--initial-maps-place-ids', dest='p_initial_maps_place_ids', action="append", metavar='INITIAL_MAPS_PLACE_IDS', help='(default: [])')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--initial-sections', dest='p_initial_sections', type=json_value, metavar="JSON")
    RUNTIME.add_clear_option(c, g, '--clear-initial-sections', 'p_initial_sections', '--initial-sections')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--initial-email-id', dest='p_initial_email_id', type=integer, metavar='INITIAL_EMAIL_ID')
    RUNTIME.add_clear_option(c, g, '--clear-initial-email-id', 'p_initial_email_id', '--initial-email-id')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--autogenerate-itinerary-options', dest='p_autogenerate_itinerary_options', type=json_value, metavar="JSON")
    RUNTIME.add_clear_option(c, g, '--clear-autogenerate-itinerary-options', 'p_autogenerate_itinerary_options', '--autogenerate-itinerary-options')
    c.add_argument('--language', dest='p_language', metavar='LANGUAGE', help='(default: en)')
    c.set_defaults(handler=_run_trips__create, flags={'body.geo_ids': '--geo-ids', 'body.type': '--type', 'body.title': '--title', 'body.start_date': '--start-date', 'body.end_date': '--end-date', 'body.privacy': '--privacy', 'body.is_map_embed': '--is-map-embed', 'body.initial_maps_place_ids': '--initial-maps-place-ids', 'body.initial_sections': '--initial-sections', 'body.initial_email_id': '--initial-email-id', 'body.autogenerate_itinerary_options': '--autogenerate-itinerary-options', 'body.language': '--language'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'create_trip'})
    c = g_trips_commands.add_parser('get-home', parents=[common], help='Home page: your trips, shared trips, guides', description='Home page: your trips, shared trips, guides', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips get-home']), formatter_class=RAW)
    c.set_defaults(handler=_run_trips__get_home, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_home'})
    c = g_trips_commands.add_parser('list-recently-viewed', parents=[common], help='Trips and guides you viewed recently', description='Trips and guides you viewed recently', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips list-recently-viewed']), formatter_class=RAW)
    c.add_argument('--offset', dest='p_offset', type=integer, metavar='OFFSET', help='`nextOffset` from the previous page')
    c.set_defaults(handler=_run_trips__list_recently_viewed, flags={'offset': '--offset'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_recently_viewed'})
    c = g_trips_commands.add_parser('get-feed', parents=[common], help="Activity feed (friends' trips, upcoming trip)", description="Activity feed (friends' trips, upcoming trip)", usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips get-feed']), formatter_class=RAW)
    c.set_defaults(handler=_run_trips__get_feed, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_feed'})
    c = g_trips_commands.add_parser('get-most-recently-edited', parents=[common], help='The trip you edited last', description='The trip you edited last', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips get-most-recently-edited']), formatter_class=RAW)
    c.set_defaults(handler=_run_trips__get_most_recently_edited, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_most_recently_edited'})
    c = g_trips_commands.add_parser('list-friends', parents=[common], help='Trips by people you follow', description='Trips by people you follow', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips list-friends']), formatter_class=RAW)
    c.set_defaults(handler=_run_trips__list_friends, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_friends_trips'})
    c = g_trips_commands.add_parser('get', parents=[common], help='A whole trip: itinerary, places, budget, checklists', description='Works without signing in when you have the key: a trip key grants access by\nitself.', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips get KEY']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--client-schema-version', dest='p_client_schema_version', type=integer, metavar='CLIENT_SCHEMA_VERSION', help='Trip schema the client understands (default: 2)')
    c.add_argument('--register-view', dest='p_register_view', action=argparse.BooleanOptionalAction, help='Count this as a view')
    c.set_defaults(handler=_run_trips__get, flags={'key': '--key', 'client_schema_version': '--client-schema-version', 'register_view': '--register-view'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_trip'})
    c = g_trips_commands.add_parser('delete', parents=[common], help='Move a trip to the trash', description='Recoverable with `trash restore` until purged.', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips delete KEY --dry-run', 'codapact-wanderlog trips delete KEY --yes']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_trips__delete, flags={'key': '--key'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'delete_trip'})
    c = g_trips_commands.add_parser('list-places', parents=[common], help='Places in a trip, by section, with metadata', description='Places in a trip, by section, with metadata', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips list-places KEY']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.set_defaults(handler=_run_trips__list_places, flags={'key': '--key'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_trip_places'})
    c = g_trips_commands.add_parser('list-sections', parents=[common], help='Section ids and headings (targets for adding places)', description='Section ids and headings (targets for adding places)', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips list-sections KEY']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.set_defaults(handler=_run_trips__list_sections, flags={'key': '--key'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_trip_sections'})
    c = g_trips_commands.add_parser('list-images', parents=[common], help='Images attached to a trip', description='Images attached to a trip', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips list-images KEY']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.set_defaults(handler=_run_trips__list_images, flags={'key': '--key'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_trip_images'})
    c = g_trips_commands.add_parser('list-forwarded-emails', parents=[common], help='Reservation emails forwarded to the trip', description='Reservation emails forwarded to the trip', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips list-forwarded-emails KEY']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.set_defaults(handler=_run_trips__list_forwarded_emails, flags={'key': '--key'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_forwarded_emails'})
    c = g_trips_commands.add_parser('export-expenses', parents=[common], help='Budget expenses as CSV', description='Columns: ID, Date, Expense, Amount, Currency, Category, Paid by, then one\ncolumn per traveller.', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips export-expenses KEY']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.set_defaults(handler=_run_trips__export_expenses, flags={'key': '--key'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'export_expenses'})
    c = g_trips_commands.add_parser('is-update-required', parents=[common], help='Whether a client schema is too old for the trip', description='Whether a client schema is too old for the trip', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips is-update-required KEY']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--client-schema-version', dest='p_client_schema_version', type=integer, metavar='CLIENT_SCHEMA_VERSION', help='(default: 2)')
    c.set_defaults(handler=_run_trips__is_update_required, flags={'key': '--key', 'client_schema_version': '--client-schema-version'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'is_update_required'})
    c = g_trips_commands.add_parser('get-distinction', parents=[common], help="A guide's badge", description="A guide's badge", usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips get-distinction KEY']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.set_defaults(handler=_run_trips__get_distinction, flags={'key': '--key'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_distinction'})
    c = g_trips_commands.add_parser('update-view-settings', parents=[common], help='Your view settings for a trip (collapsed sections, currency)', description='Your view settings for a trip (collapsed sections, currency)', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips update-view-settings KEY --web-collapsed-sections @web-collapsed-sections.json', 'codapact-wanderlog trips update-view-settings KEY --web-collapsed-sections @web-collapsed-sections.json --dry-run']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--web-collapsed-sections', dest='p_web_collapsed_sections', type=json_present, metavar="JSON")
    c.add_argument('--mobile-collapsed-sections', dest='p_mobile_collapsed_sections', type=json_present, metavar="JSON")
    c.add_argument('--last-currency-code', dest='p_last_currency_code', metavar='LAST_CURRENCY_CODE')
    c.set_defaults(handler=_run_trips__update_view_settings, flags={'key': '--key', 'body.settings.web_collapsed_sections': '--web-collapsed-sections', 'body.settings.mobile_collapsed_sections': '--mobile-collapsed-sections', 'body.settings.last_currency_code': '--last-currency-code'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'update_trip_view_settings', 'requires_one_of': [['--web-collapsed-sections', '--mobile-collapsed-sections', '--last-currency-code']]})
    c = g_trips_commands.add_parser('register-view', parents=[common], help='Record a view of a trip or guide', description='Record a view of a trip or guide', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips register-view KEY', 'codapact-wanderlog trips register-view KEY --dry-run']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.set_defaults(handler=_run_trips__register_view, flags={'key': '--key'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'register_view'})
    c = g_trips_commands.add_parser('like', parents=[common], help='Like or unlike a guide', description='Like or unlike a guide', usage='%(prog)s KEY --liked [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips like KEY --liked', 'codapact-wanderlog trips like KEY --liked --dry-run']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--liked', dest='p_liked', action=argparse.BooleanOptionalAction, required=True)
    c.set_defaults(handler=_run_trips__like, flags={'key': '--key', 'body.liked': '--liked'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'like_trip'})
    c = g_trips_commands.add_parser('get-likes', parents=[common], help='Your like state for several trips', description='Your like state for several trips', usage='%(prog)s --keys KEYS [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips get-likes --keys KEYS', 'codapact-wanderlog trips get-likes --keys KEYS --dry-run']), formatter_class=RAW)
    c.add_argument('--keys', dest='p_keys', action="append", metavar='KEYS', required=True)
    c.set_defaults(handler=_run_trips__get_likes, flags={'body.keys': '--keys'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_likes'})
    c = g_trips_commands.add_parser('create-guide-from', parents=[common], help='Copy a trip into a new guide', description='Copy a trip into a new guide', usage='%(prog)s KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips create-guide-from KEY', 'codapact-wanderlog trips create-guide-from KEY --dry-run']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.set_defaults(handler=_run_trips__create_guide_from, flags={'key': '--key'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'create_guide_from_trip'})
    c = g_trips_commands.add_parser('set-destination', parents=[common], help="Change a trip's main destination", description="Change a trip's main destination", usage='%(prog)s KEY GEO_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips set-destination KEY GEO_ID', 'codapact-wanderlog trips set-destination KEY GEO_ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_key', metavar='KEY', nargs='?', default=argparse.SUPPRESS, help='Trip edit key (`key` in `trips list`; the 16-character id in the trip URL). It grants access by itself: treat it like a password.')
    c.add_argument('p_geo_id', metavar='GEO_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--key', dest='p_key', default=argparse.SUPPRESS, metavar='KEY', help='same as KEY')
    c.add_argument('--geo-id', dest='p_geo_id', default=argparse.SUPPRESS, type=integer, metavar='GEO_ID', help='same as GEO_ID')
    c.set_defaults(handler=_run_trips__set_destination, flags={'key': '--key', 'geo_id': '--geo-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'set_trip_destination'})
    c = g_trips_commands.add_parser('get-journal', parents=[common], help="A trip's travel journal (read-only view)", description="A trip's travel journal (read-only view)", usage='%(prog)s JOURNAL_KEY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog trips get-journal JOURNAL_KEY']), formatter_class=RAW)
    c.add_argument('p_journal_key', metavar='JOURNAL_KEY', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--journal-key', dest='p_journal_key', default=argparse.SUPPRESS, metavar='JOURNAL_KEY', help='same as JOURNAL_KEY')
    c.set_defaults(handler=_run_trips__get_journal, flags={'journal_key': '--journal-key'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_journal'})
    g_users = commands.add_parser('users', help='get-following-state, get-leaderboard, list-followed-who-visited, … (6 commands)', description="Run 'codapact-wanderlog users COMMAND --help' for a command's options and examples.")
    g_users_commands = g_users.add_subparsers(dest="g_users", metavar="COMMAND", required=True)
    c = g_users_commands.add_parser('search', parents=[common_query], help='Find users by name or username', description='Find users by name or username', usage='%(prog)s QUERY [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog users search QUERY'], ('query',)), formatter_class=RAW)
    c.add_argument('p_query', metavar='QUERY', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--query', dest='p_query', default=argparse.SUPPRESS, metavar='QUERY', help='same as QUERY')
    c.set_defaults(handler=_run_users__search, flags={'query': '--query'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'search_users', 'shadows': ['query']})
    c = g_users_commands.add_parser('get-leaderboard', parents=[common], help='Most-travelled users', description='Most-travelled users', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog users get-leaderboard']), formatter_class=RAW)
    c.set_defaults(handler=_run_users__get_leaderboard, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_leaderboard'})
    c = g_users_commands.add_parser('list-follows', parents=[common], help='Who a user follows and is followed by', description='Who a user follows and is followed by', usage='%(prog)s USER_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog users list-follows USER_ID']), formatter_class=RAW)
    c.add_argument('p_user_id', metavar='USER_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--user-id', dest='p_user_id', default=argparse.SUPPRESS, type=integer, metavar='USER_ID', help='same as USER_ID')
    c.set_defaults(handler=_run_users__list_follows, flags={'user_id': '--user-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_follows'})
    c = g_users_commands.add_parser('get-following-state', parents=[common], help='Whether you follow each of these users', description='Whether you follow each of these users', usage='%(prog)s --user-ids USER_IDS [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog users get-following-state --user-ids USER_IDS', 'codapact-wanderlog users get-following-state --user-ids USER_IDS --dry-run']), formatter_class=RAW)
    c.add_argument('--user-ids', dest='p_user_ids', action="append", type=integer, metavar='USER_IDS', required=True)
    c.set_defaults(handler=_run_users__get_following_state, flags={'body.user_ids': '--user-ids'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_following_state'})
    c = g_users_commands.add_parser('list-followed-who-visited', parents=[common], help='People you follow who visited a destination', description='People you follow who visited a destination', usage='%(prog)s GEO_ID [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog users list-followed-who-visited GEO_ID']), formatter_class=RAW)
    c.add_argument('p_geo_id', metavar='GEO_ID', nargs='?', default=argparse.SUPPRESS, type=integer)
    c.add_argument('--geo-id', dest='p_geo_id', default=argparse.SUPPRESS, type=integer, metavar='GEO_ID', help='same as GEO_ID')
    c.set_defaults(handler=_run_users__list_followed_who_visited, flags={'geo_id': '--geo-id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'list_followed_who_visited'})
    c = g_users_commands.add_parser('set-following', parents=[common], help='Follow or unfollow users', description='Follow or unfollow users', usage='%(prog)s --user-ids-to-follow USER_IDS_TO_FOLLOW --following [options]', epilog=RUNTIME.command_epilog(['codapact-wanderlog users set-following --user-ids-to-follow USER_IDS_TO_FOLLOW --following', 'codapact-wanderlog users set-following --user-ids-to-follow USER_IDS_TO_FOLLOW --following --dry-run']), formatter_class=RAW)
    c.add_argument('--user-ids-to-follow', dest='p_user_ids_to_follow', action="append", type=integer, metavar='USER_IDS_TO_FOLLOW', required=True)
    c.add_argument('--following', dest='p_following', action=argparse.BooleanOptionalAction, required=True)
    c.set_defaults(handler=_run_users__set_following, flags={'body.user_ids_to_follow': '--user-ids-to-follow', 'body.following': '--following'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'set_following'})
    RUNTIME.add_builtins(commands)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments, run one command, and return the exit code."""
    return RUNTIME.main(
        build_parser, lambda options: Client(**options), _api_model, argv
    )
