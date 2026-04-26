# instaloader-mcp

An MCP server that fetches Instagram post data (images, captions, author info) via [instaloader](https://instaloader.github.io/) — a well-established open-source Python library for downloading Instagram content without the official API.

## Tools

### `instagram_get_post`

Fetch an Instagram post by URL or shortcode.

**Input:** a post URL (`https://www.instagram.com/p/<shortcode>/`) or a bare shortcode.

**Returns** a JSON object:

| Field | Type | Description |
|---|---|---|
| `shortcode` | string | The post's shortcode |
| `media_items` | array | List of `{ url }` objects for each image. Carousel posts include all images; video posts return an empty list. |
| `caption` | string | Post caption (empty string if none) |
| `author_username` | string | Owner's Instagram username |
| `author_full_name` | string | Owner's display name |
| `post_date_utc` | string | Post timestamp in ISO 8601 UTC |

## Run with Docker

```bash
docker compose up -d
```

The server listens on `http://localhost:3001` (mapped from container port 3000).

## MCP client config

```json
{
  "mcpServers": {
    "instaloader-mcp": {
      "url": "http://localhost:3001/mcp"
    }
  }
}
```

## Health check

```bash
curl http://localhost:3001/health
```

## Local development

```bash
pip install -r requirements.txt
uvicorn src.main:app --reload --port 3000
```
