"""适配器注册表：每个应用一个适配器，负责健康检查 URL 与 webhook 事件解析。"""

from . import beszel, bookstack, changedetection, docuseal, donetick, gitea, grist, homarr, homebox, immich, kavita, librechat, linkwarden, mealie, memos, miniflux, n8n, nextcloud, notify, outline, paperless, pocketbase, searxng, semaphore, shlink, tooljet, uptime_kuma, vaultwarden, wallabag, watchyourlan, wekan

ADAPTERS = {
    "beszel": beszel,
    "bookstack": bookstack,
    "changedetection": changedetection,
    "docuseal": docuseal,
    "donetick": donetick,
    "gitea": gitea,
    "grist": grist,
    "homarr": homarr,
    "homebox": homebox,
    "immich": immich,
    "kavita": kavita,
    "librechat": librechat,
    "linkwarden": linkwarden,
    "mealie": mealie,
    "memos": memos,
    "miniflux": miniflux,
    "n8n": n8n,
    "nextcloud": nextcloud,
    "paperless": paperless,
    "searxng": searxng,
    "semaphore": semaphore,
    "shlink": shlink,
    "tooljet": tooljet,
    "wallabag": wallabag,
    "watchyourlan": watchyourlan,
    "notify": notify,
    "outline": outline,
    "pocketbase": pocketbase,
    "uptime-kuma": uptime_kuma,
    "vaultwarden": vaultwarden,
    "wekan": wekan,
}

DEFAULT_ADAPTER = wekan


def load_adapter(name: str):
    return ADAPTERS.get(str(name or "").strip().lower(), DEFAULT_ADAPTER)
