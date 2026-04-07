# API reference (v1)

Base URL: `/api/v1/`

## Auth
- `POST /auth/register/` — register user.
- `POST /auth/login/` — login and get JWT pair.
- `POST /auth/refresh/` — refresh access token.

## Accounts
- `GET/PATCH /accounts/me/` — current profile.
- `POST /accounts/{user_id}/follow/` — follow/unfollow user.

## Posts
- `GET/POST /posts/` — list/create posts (carousel media).
- `GET /posts/{id}/` — post details and unique view creation.
- `POST /posts/{id}/like/` — like/unlike.
- `POST /posts/{id}/save/` — save/unsave bookmark.
- `POST /posts/comments/` — create post comment/reply.

## Stories
- `GET/POST /stories/` — active stories.
- `GET /stories/{id}/` — story detail + unique view.
- `POST /stories/{id}/like/` — story reaction.
- `POST /stories/comments/` — create story comment.
- Expired stories are removed by Celery task hourly.

## Chats
- `GET/POST /chats/` — list/create private or group chat.
- `GET/POST /chats/{chat_id}/messages/` — list/send messages.
- `POST /chats/messages/{message_id}/delete-for-all/` — soft delete message.

### WebSocket
- `ws://host/ws/chats/{chat_id}/`
  - Send: `{ "text": "hello" }`
  - Receive: `{ "id": 1, "sender_id": 2, "text": "hello" }`

## Notifications
- `GET /notifications/` — in-app notifications list.
- `POST /notifications/devices/` — save FCM device token.

## Pagination and filtering
- Page-number pagination enabled globally (`page`, `page_size`).
- Default `page_size=10`, max `page_size=50`.
