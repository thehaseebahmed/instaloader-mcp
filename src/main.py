import os
import re
import json
import instaloader
from mcp.server.fastmcp import FastMCP
from fastapi import FastAPI

PORT = int(os.environ.get("MCP_PORT", "3000"))

mcp_server = FastMCP("instaloader-mcp", version="1.0.0")


def _extract_shortcode(s: str) -> str:
    m = re.search(r"/(?:p|reel|tv)/([A-Za-z0-9_-]+)", s)
    return m.group(1) if m else s.strip("/")


@mcp_server.tool()
def instagram_get_post(url_or_shortcode: str) -> str:
    """Fetch an Instagram post's images, caption, author details, and post date.
    Returns all images for carousel posts. Video posts return an empty media_items list."""
    shortcode = _extract_shortcode(url_or_shortcode)
    L = instaloader.Instaloader()
    post = instaloader.Post.from_shortcode(L.context, shortcode)

    if post.typename == "GraphSidecar":
        media_items = [
            {"url": node.display_url}
            for node in post.get_sidecar_nodes()
            if not node.is_video
        ]
    elif not post.is_video:
        media_items = [{"url": post.url}]
    else:
        media_items = []

    result = {
        "shortcode": shortcode,
        "media_items": media_items,
        "caption": post.caption or "",
        "author_username": post.owner_username,
        "author_full_name": post.owner_profile.full_name,
        "post_date_utc": post.date_utc.isoformat(),
    }
    return json.dumps(result, ensure_ascii=False)


app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


app.mount("/", mcp_server.streamable_http_app())
