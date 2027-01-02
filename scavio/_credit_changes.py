"""Announced credit price changes.

``CREDITS_FROM`` maps a path to its credits from ``starts_at(path)`` on. ``scavio/_catalog.json.gz``
and ``scavio/_spec.py`` hold the credits before that date. After it, sync the catalog, put the
new numbers in the spec and empty the table.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

STARTS_AT = datetime(2027, 1, 31, tzinfo=timezone.utc)

CREDITS_FROM: dict[str, int] = {
    "/api/v1/aliexpress/seller-products": 2,
    "/api/v1/behance/search/users": 2,
    "/api/v1/bluesky/post/thread": 3,
    "/api/v1/bluesky/profile": 2,
    "/api/v1/bluesky/search/users": 2,
    "/api/v1/bluesky/user/followers": 2,
    "/api/v1/bluesky/user/following": 2,
    "/api/v1/bluesky/user/posts": 2,
    "/api/v1/deviantart/popular": 2,
    "/api/v1/deviantart/post": 4,
    "/api/v1/deviantart/profile": 4,
    "/api/v1/deviantart/search": 2,
    "/api/v1/deviantart/user/posts": 2,
    "/api/v1/discord/server/widget": 5,
    "/api/v1/discord/servers": 2,
    "/api/v1/discourse/latest": 14,
    "/api/v1/discourse/search": 13,
    "/api/v1/discourse/topic": 5,
    "/api/v1/douban/chart": 12,
    "/api/v1/douban/group/topic": 2,
    "/api/v1/douban/person": 6,
    "/api/v1/douban/profile": 9,
    "/api/v1/douban/search": 2,
    "/api/v1/douban/subject": 3,
    "/api/v1/douban/subject/comments": 7,
    "/api/v1/dribbble/profile": 6,
    "/api/v1/dribbble/search": 2,
    "/api/v1/dribbble/search/users": 2,
    "/api/v1/gab/post": 2,
    "/api/v1/gab/post/comments": 2,
    "/api/v1/gab/profile": 2,
    "/api/v1/gab/user/posts": 2,
    "/api/v1/hackernews/ask": 6,
    "/api/v1/hackernews/front-page": 8,
    "/api/v1/hackernews/post/comments": 21,
    "/api/v1/hackernews/search": 6,
    "/api/v1/hackernews/show": 6,
    "/api/v1/hema/store": 3,
    "/api/v1/juejin/recommended": 21,
    "/api/v1/lemmy/community/comments": 2,
    "/api/v1/lemmy/community/posts": 2,
    "/api/v1/lemmy/feed": 2,
    "/api/v1/lemmy/search": 2,
    "/api/v1/linkedin/company": 12,
    "/api/v1/linkedin/company/posts": 72,
    "/api/v1/linkedin/job": 72,
    "/api/v1/linkedin/person": 12,
    "/api/v1/linkedin/person/about": 12,
    "/api/v1/linkedin/person/posts": 72,
    "/api/v1/linkedin/post": 12,
    "/api/v1/linkedin/post/comments": 72,
    "/api/v1/linkedin/search/jobs": 72,
    "/api/v1/lobsters/tags": 5,
    "/api/v1/mastodon/profile": 2,
    "/api/v1/mastodon/timeline": 2,
    "/api/v1/mastodon/trending": 2,
    "/api/v1/mastodon/user/posts": 2,
    "/api/v1/medium/publication": 9,
    "/api/v1/medium/publication/posts": 2,
    "/api/v1/medium/search/tags": 5,
    "/api/v1/medium/tag/posts": 2,
    "/api/v1/medium/user/posts": 2,
    "/api/v1/nextdoor/city/neighborhoods": 2,
    "/api/v1/nextdoor/profile": 2,
    "/api/v1/nodeseek/profile": 9,
    "/api/v1/patreon/creators": 2,
    "/api/v1/patreon/profile": 2,
    "/api/v1/patreon/user/posts": 2,
    "/api/v1/producthunt/product": 4,
    "/api/v1/producthunt/product/reviews": 2,
    "/api/v1/producthunt/trending": 2,
    "/api/v1/ptt/board/posts": 19,
    "/api/v1/ptt/boards/directory": 5,
    "/api/v1/ptt/boards/trending": 5,
    "/api/v1/ptt/search": 19,
    "/api/v1/qvc/category": 2,
    "/api/v1/qvc/on-air": 2,
    "/api/v1/qvc/product": 2,
    "/api/v1/qvc/products": 2,
    "/api/v1/qvc/program-guide": 2,
    "/api/v1/qvc/recently-aired": 2,
    "/api/v1/qvc/reviews": 2,
    "/api/v1/qvc/search": 2,
    "/api/v1/qvc/suggestions": 2,
    "/api/v1/qvc/todays-special": 2,
    "/api/v1/redfin/market": 2,
    "/api/v1/redfin/property": 2,
    "/api/v1/redfin/search": 2,
    "/api/v1/sallybeauty/brands": 2,
    "/api/v1/sallybeauty/category": 2,
    "/api/v1/sallybeauty/clearance": 2,
    "/api/v1/sallybeauty/product": 2,
    "/api/v1/sallybeauty/reviews": 2,
    "/api/v1/sallybeauty/search": 2,
    "/api/v1/sallybeauty/store-stock": 2,
    "/api/v1/sallybeauty/stores": 2,
    "/api/v1/sallybeauty/suggestions": 2,
    "/api/v1/snapchat/post": 2,
    "/api/v1/snapchat/profile": 2,
    "/api/v1/snapchat/user/posts": 2,
    "/api/v1/snapchat/user/stories": 2,
    "/api/v1/sspai/recommended": 12,
    "/api/v1/stackoverflow/post/answers": 19,
    "/api/v1/stackoverflow/profile": 9,
    "/api/v1/stackoverflow/search": 6,
    "/api/v1/stackoverflow/trending": 6,
    "/api/v1/substack/post": 2,
    "/api/v1/substack/post/comments": 2,
    "/api/v1/substack/publication": 2,
    "/api/v1/substack/publication/posts": 2,
    "/api/v1/substack/search": 2,
    "/api/v1/substack/user/notes": 2,
    "/api/v1/toutiao/trending": 10,
    "/api/v1/truthsocial/post": 2,
    "/api/v1/truthsocial/profile": 2,
    "/api/v1/truthsocial/trending": 2,
    "/api/v1/truthsocial/user/posts": 2,
    "/api/v1/truthsocial/user/replies": 2,
    "/api/v1/tumblr/profile": 2,
    "/api/v1/tumblr/tag": 19,
    "/api/v1/tumblr/user/posts": 19,
    "/api/v1/v2ex/node/posts": 12,
    "/api/v1/v2ex/profile": 9,
    "/api/v1/v2ex/trending": 11,
    "/api/v1/vk/community": 2,
    "/api/v1/vk/user/posts": 8,
    "/api/v1/wechat-channels/profile": 12,
    "/api/v1/wechat-channels/video": 10,
    "/api/v1/wechat-channels/video/comments": 12,
    "/api/v1/wechat/account": 12,
    "/api/v1/wechat/account/articles": 12,
    "/api/v1/wechat/account/articles/today": 12,
    "/api/v1/wechat/article": 8,
    "/api/v1/wechat/article/comments": 10,
    "/api/v1/wechat/article/comments/replies": 10,
    "/api/v1/wechat/article/metrics": 8,
    "/api/v1/wechat/search": 12,
    "/api/v1/xiaohongshu/hashtag": 8,
    "/api/v1/xiaohongshu/hashtag/posts": 8,
    "/api/v1/xiaohongshu/post": 8,
    "/api/v1/xiaohongshu/post/comments": 8,
    "/api/v1/xiaohongshu/post/comments/replies": 8,
    "/api/v1/xiaohongshu/post/video": 8,
    "/api/v1/xiaohongshu/product": 8,
    "/api/v1/xiaohongshu/product/reviews": 8,
    "/api/v1/xiaohongshu/profile": 8,
    "/api/v1/xiaohongshu/search": 8,
    "/api/v1/xiaohongshu/search/products": 8,
    "/api/v1/xiaohongshu/search/suggestions": 8,
    "/api/v1/xiaohongshu/search/users": 8,
    "/api/v1/xiaohongshu/trending": 8,
    "/api/v1/xiaohongshu/trending/searches": 8,
    "/api/v1/xiaohongshu/user/followers": 8,
    "/api/v1/xiaohongshu/user/following": 8,
    "/api/v1/xiaohongshu/user/posts": 8,
    "/api/v1/youtube/streams": 6,
    "/api/v2/instagram/user/reels": 2,
    "/api/v2/kuaishou/user/posts": 2,
    "/api/v2/tiktok-shop/search": 2,
    "/api/v2/youtube/channel/videos": 2,
}

# The QVC + HSN and Sally Beauty changes start earlier than the rest.
OWN_START = datetime(2027, 1, 10, tzinfo=timezone.utc)


def starts_at(path: str) -> datetime:
    """When the announced price of this path starts."""
    return OWN_START if path.startswith(("/api/v1/qvc/", "/api/v1/sallybeauty/")) else STARTS_AT


def _plural(credits: int) -> str:
    return f"{credits} credit{'' if credits == 1 else 's'}"


def announced(path: str, credits: int) -> str:
    """``1 credit``, or ``1 credit (2 from January 31, 2027)`` when a change is announced."""
    new = CREDITS_FROM.get(path)
    if new is None:
        return _plural(credits)
    start = starts_at(path)
    return f"{_plural(credits)} ({new} from {start:%B} {start.day}, {start.year})"


def _active(path: str, now: Optional[datetime]) -> bool:
    return (now or datetime.now(timezone.utc)) >= starts_at(path)


def credits_now(path: str, credits: int, now: Optional[datetime] = None) -> int:
    """Credits a call to this path costs now, given its credits before the change."""
    return CREDITS_FROM.get(path, credits) if _active(path, now) else credits


def credits_text(path: str, credits: int, now: Optional[datetime] = None) -> str:
    """The price in words: both prices before the change, the new one after it."""
    if _active(path, now):
        return _plural(credits_now(path, credits, now))
    return announced(path, credits)
