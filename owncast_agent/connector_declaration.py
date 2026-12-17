"""What Owncast provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Run an Owncast live-streaming server: see who is watching, moderate chat, "
        "and change the stream, appearance, federation and notification settings."
    ),
    asks=(
        "Is my stream live, and how many people are watching right now?",
        "Hide the last chat message and ban the IP address that sent it.",
        "Change the stream title to Friday build night and update the welcome message.",
    ),
    example=ProfileExample(
        tool="owncast_get_status",
        arguments={},
        text="Returns whether the stream is online, the viewer count and the stream title; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Stream status and viewers",
            can_do="See whether the stream is live, who is watching now and over time, past broadcasts and the broadcaster.",
            tools=(
                "owncast_get_status",
                "owncast_external_get_status",
                "owncast_status_admin",
                "owncast_get_active_viewers",
                "owncast_get_viewers_over_time",
                "owncast_get_stream_history",
                "owncast_ping",
                "owncast_disconnect_inbound_connection",
            ),
        ),
        ProfilePurpose(
            purpose="Server health and logs",
            can_do="Read hardware statistics, video playback metrics, logs and warnings, and use the Prometheus endpoint.",
            tools=(
                "owncast_get_hardware_stats",
                "owncast_get_video_playback_metrics",
                "owncast_report_playback_metrics",
                "owncast_get_logs",
                "owncast_get_warnings",
                "owncast_*_prometheus_api",
            ),
        ),
        ProfilePurpose(
            purpose="Stream title and video",
            can_do="Change the stream title and the video settings: stream keys, latency, output variants, codec, ffmpeg path, RTMP port, storage and serving endpoint.",
            tools=(
                "owncast_set_stream_title",
                "owncast_external_set_stream_title",
                "owncast_set_stream_keys",
                "owncast_set_stream_latency_level",
                "owncast_set_stream_output_variants",
                "owncast_get_video_stream_output_variants",
                "owncast_set_video_codec",
                "owncast_set_ffmpeg_path",
                "owncast_set_rtmpserver_port",
                "owncast_set_s3_configuration",
                "owncast_set_video_serving_endpoint",
            ),
        ),
        ProfilePurpose(
            purpose="Site identity and appearance",
            can_do="Read the server configuration and change the name, summary, welcome message, logo, favicon, styles, tags, social links and other page content.",
            tools=(
                "owncast_get_server_config",
                "owncast_get_web_config",
                "owncast_get_all_social_platforms",
                "owncast_set_server_name",
                "owncast_set_server_summary",
                "owncast_set_server_welcome_message",
                "owncast_set_server_url",
                "owncast_set_tags",
                "owncast_set_nsfw",
                "owncast_set_logo",
                "owncast_set_favicon",
                "owncast_reset_favicon",
                "owncast_set_custom_*",
                "owncast_set_extra_page_content",
                "owncast_set_social_handles",
                "owncast_set_external_actions",
                "owncast_set_hide_viewer_count",
            ),
        ),
        ProfilePurpose(
            purpose="Network and admin access",
            can_do="Change the web server address and port, the websocket host and the admin password, and control directory listing and search indexing.",
            tools=(
                "owncast_set_web_server_ip",
                "owncast_set_web_server_port",
                "owncast_set_socket_host_override",
                "owncast_set_admin_password",
                "owncast_set_directory_enabled",
                "owncast_set_disable_search_indexing",
                "owncast_get_ypresponse",
                "owncast_reset_ypregistration",
            ),
        ),
        ProfilePurpose(
            purpose="Chat messages",
            can_do="Read chat history and send chat, system and bot messages, and hide or show messages.",
            tools=(
                "owncast_get_chat_messages",
                "owncast_get_chat_messages_admin",
                "owncast_external_get_chat_messages",
                "owncast_send_*",
                "owncast_update_message_visibility*",
                "owncast_external_update_message_visibility",
            ),
        ),
        ProfilePurpose(
            purpose="Chat users and moderation",
            can_do="See connected chat users, enable or disable users, name moderators, ban IP addresses and set chat rules such as spam protection and username lists.",
            tools=(
                "owncast_get_connected_chat_clients",
                "owncast_external_get_connected_chat_clients",
                "owncast_get_user_details",
                "owncast_external_get_user_details",
                "owncast_get_disabled_users",
                "owncast_get_moderators",
                "owncast_update_user_*",
                "owncast_register_anonymous_chat_user",
                "owncast_ban_ipaddress",
                "owncast_unban_ipaddress",
                "owncast_get_ipaddress_bans",
                "owncast_set_chat_*",
                "owncast_set_enable_established_chat_user_mode",
                "owncast_set_forbidden_username_list",
                "owncast_set_suggested_username_list",
            ),
        ),
        ProfilePurpose(
            purpose="Custom emoji",
            can_do="List, upload and delete the custom emoji of the chat.",
            tools=(
                "owncast_get_custom_emoji_list",
                "owncast_upload_custom_emoji",
                "owncast_delete_custom_emoji",
            ),
        ),
        ProfilePurpose(
            purpose="Fediverse",
            can_do="Manage followers and follow requests, post to the fediverse and change the federation settings.",
            tools=(
                "owncast_set_federation_*",
                "owncast_get_followers",
                "owncast_get_followers_admin",
                "owncast_get_blocked_and_rejected_followers",
                "owncast_get_pending_follow_requests",
                "owncast_approve_follower",
                "owncast_get_federated_actions",
                "owncast_remote_follow",
                "owncast_register_fediverse_otprequest",
                "owncast_verify_fediverse_otprequest",
            ),
        ),
        ProfilePurpose(
            purpose="Sign-in with IndieAuth",
            can_do="Run the steps of an IndieAuth sign-in for chat users.",
            tools=("owncast_handle_indie_auth_*", "owncast_start_indie_auth_flow"),
        ),
        ProfilePurpose(
            purpose="Notifications",
            can_do="Set up browser and Discord notifications for going live and register a viewer for them.",
            tools=(
                "owncast_set_browser_notification_configuration",
                "owncast_set_discord_notification_configuration",
                "owncast_register_for_live_notifications",
            ),
        ),
        ProfilePurpose(
            purpose="Webhooks and API access",
            can_do="List, create and delete webhooks and access tokens for external applications.",
            tools=(
                "owncast_*_webhook",
                "owncast_get_webhooks",
                "owncast_*_external_apiuser",
                "owncast_get_external_apiusers",
            ),
        ),
        ProfilePurpose(
            purpose="Server updates",
            can_do="See which auto-update options exist, start an update and restart the server.",
            tools=("owncast_auto_update_*",),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load live Owncast telemetry into the knowledge graph as typed nodes.",
            tools=("owncast_ingest_telemetry",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="OWNCAST_URL",
            required=True,
            meaning="The address of your Owncast server.",
            example="https://stream.example.com",
        ),
        ProfileSetting(
            name="OWNCAST_TOKEN",
            required=True,
            meaning="An admin or integration access token, created in the Owncast admin.",
            example="your-access-token",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Owncast",
    dashboard=DashboardCard(
        widget_type="owncast",
        name="Owncast",
        category="Media",
        icon="radio",
        env_prefix="OWNCAST",
    ),
    profile=PROFILE,
)
