"""The closed answers of the two configuration reads.

The admin configuration of the server holds the admin password, the stream keys,
the S3 credentials and the Discord webhook. The models name every other field;
a field they do not name is never served.
"""

# Row: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R024
from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict

__all__ = ["AdminServerConfig", "WebConfig"]


class _Answer(BaseModel):
    """Only named fields; an unknown field of the server is dropped."""

    model_config = ConfigDict(extra="ignore")


class SocialHandle(_Answer):
    """The social handle part of a configuration."""

    platform: str | None = None
    url: str | None = None
    icon: str | None = None


class AdminWebConfig(_Answer):
    """The admin web config part of a configuration."""

    appearanceVariables: dict[str, Any] | None = None
    version: str | None = None
    welcomeMessage: str | None = None
    offlineMessage: str | None = None
    logo: str | None = None
    name: str | None = None
    extraPageContent: str | None = None
    streamTitle: str | None = None
    customStyles: str | None = None
    customJavascript: str | None = None
    summary: str | None = None
    tags: list[str] | None = None
    socialHandles: list[SocialHandle] | None = None
    nsfw: bool | None = None


class BrowserNotificationConfiguration(_Answer):
    """The browser notification configuration part of a configuration."""

    goLiveMessage: str | None = None
    enabled: bool | None = None


class DiscordNotificationConfiguration(_Answer):
    """The discord notification configuration part of a configuration."""

    goLiveMessage: str | None = None
    enabled: bool | None = None
    webhookSet: bool = False


class AdminNotificationsConfig(_Answer):
    """The admin notifications config part of a configuration."""

    browser: BrowserNotificationConfiguration | None = None
    discord: DiscordNotificationConfiguration | None = None


class AdminYPInfo(_Answer):
    """The admin ypinfo part of a configuration."""

    instanceUrl: str | None = None
    enabled: bool | None = None


class S3Info(_Answer):
    """The s3 info part of a configuration."""

    endpoint: str | None = None
    bucket: str | None = None
    region: str | None = None
    acl: str | None = None
    pathPrefix: str | None = None
    enabled: bool | None = None
    forcePathStyle: bool | None = None
    credentialsSet: bool = False


class AdminFederationConfig(_Answer):
    """The admin federation config part of a configuration."""

    username: str | None = None
    goLiveMessage: str | None = None
    blockedDomains: list[str] | None = None
    enabled: bool | None = None
    isPrivate: bool | None = None
    showEngagement: bool | None = None


class ExternalAction(_Answer):
    """The external action part of a configuration."""

    url: str | None = None
    html: str | None = None
    title: str | None = None
    description: str | None = None
    icon: str | None = None
    color: str | None = None
    openExternally: bool | None = None


class StreamOutputVariant(_Answer):
    """The stream output variant part of a configuration."""

    name: str | None = None
    videoPassthrough: bool | None = None
    audioPassthrough: bool | None = None
    videoBitrate: int | None = None
    audioBitrate: int | None = None
    scaledWidth: int | None = None
    scaledHeight: int | None = None
    framerate: int | None = None
    cpuUsageLevel: int | None = None


class AdminVideoSettings(_Answer):
    """The admin video settings part of a configuration."""

    videoQualityVariants: list[StreamOutputVariant] | None = None
    latencyLevel: int | None = None


class AdminServerConfig(_Answer):
    """The server configuration without its secrets; each secret answers only whether it is set."""

    instanceDetails: AdminWebConfig | None = None
    notifications: AdminNotificationsConfig | None = None
    yp: AdminYPInfo | None = None
    ffmpegPath: str | None = None
    socketHostOverride: str | None = None
    webServerIP: str | None = None
    videoCodec: str | None = None
    videoServingEndpoint: str | None = None
    s3: S3Info | None = None
    federation: AdminFederationConfig | None = None
    supportedCodecs: list[str] | None = None
    externalActions: list[ExternalAction] | None = None
    forbiddenUsernames: list[str] | None = None
    suggestedUsernames: list[str] | None = None
    videoSettings: AdminVideoSettings | None = None
    rtmpServerPort: int | None = None
    webServerPort: int | None = None
    chatDisabled: bool | None = None
    chatJoinMessagesEnabled: bool | None = None
    chatEstablishedUserMode: bool | None = None
    disableSearchIndexing: bool | None = None
    streamKeyOverridden: bool | None = None
    hideViewerCount: bool | None = None
    adminPasswordSet: bool = False
    streamKeyCount: int = 0


class BrowserConfig(_Answer):
    """The browser config part of a configuration."""

    publicKey: str | None = None
    enabled: bool | None = None


class NotificationConfig(_Answer):
    """The notification config part of a configuration."""

    browser: BrowserConfig | None = None


class FederationConfig(_Answer):
    """The federation config part of a configuration."""

    account: str | None = None
    followerCount: int | None = None
    enabled: bool | None = None


class AuthenticationConfig(_Answer):
    """The authentication config part of a configuration."""

    indieAuthEnabled: bool | None = None


class WebConfig(_Answer):
    """The public configuration the web page reads."""

    appearanceVariables: dict[str, Any] | None = None
    name: str | None = None
    customStyles: str | None = None
    streamTitle: str | None = None
    offlineMessage: str | None = None
    logo: str | None = None
    version: str | None = None
    socketHostOverride: str | None = None
    extraPageContent: str | None = None
    summary: str | None = None
    tags: list[str] | None = None
    socialHandles: list[SocialHandle] | None = None
    externalActions: list[ExternalAction] | None = None
    notifications: NotificationConfig | None = None
    federation: FederationConfig | None = None
    maxSocketPayloadSize: int | None = None
    hideViewerCount: bool | None = None
    chatDisabled: bool | None = None
    chatRequireAuthentication: bool | None = None
    nsfw: bool | None = None
    authentication: AuthenticationConfig | None = None


def server_config(raw: dict[str, Any]) -> AdminServerConfig:
    """The admin configuration as served: every named field, and whether a secret is set."""
    answer = AdminServerConfig.model_validate(raw)
    answer.adminPasswordSet = bool(raw.get("adminPassword"))
    answer.streamKeyCount = len(raw.get("streamKeys") or [])
    storage = raw.get("s3") or {}
    if answer.s3 is not None:
        answer.s3.credentialsSet = bool(
            storage.get("accessKey") and storage.get("secret")
        )
    discord = (raw.get("notifications") or {}).get("discord") or {}
    if answer.notifications is not None and answer.notifications.discord is not None:
        answer.notifications.discord.webhookSet = bool(discord.get("webhook"))
    return answer
