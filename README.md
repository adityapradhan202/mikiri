# Mikiri

A simple support ticket bot for Discord.

## Features

- Users can open support tickets.
- Moderators and staff can count, review and close tickets.
- The user gets a notification when their ticket is closed.
- Moderators and staff can delete closed tickets.
- Edited and deleted messages are logged to a secret channel.
- Everything is done through slash commands.

## Commands

| Command | What it does | Who can use it |
| --- | --- | --- |
| `/create-ticket` | Open a ticket with a title and description | Everyone |
| `/count-tickets` | Count open tickets | Moderators, staff |
| `/show-tickets` | List recent open tickets (max 15) | Moderators, staff |
| `/show-closed-tickets` | List recent closed tickets (max 15) | Moderators, staff |
| `/view-ticket` | View a ticket's details | Moderators, staff |
| `/close-ticket` | Close a ticket and notify the user | Moderators, staff |
| `/delete-closed-ticket` | Delete a closed ticket | Moderators, staff |
| `/setup` | Post ticket instructions in the ticket channel | Moderators, staff |

## Database design

A minimal design with two tables, `users` and `tickets`, where one user can have many tickets. See [`models.py`](src/mikiri/database/models.py).

## Installation

You need Python 3.12+, [uv](https://docs.astral.sh/uv/) and a MySQL database.

### 1. Clone the repo and dowload dependencies

```bash
git clone https://github.com/adityapradhan202/mikiri.git
cd mikiri
uv sync
```

### 2. Set up the bot in the Discord Developer Portal

Create an application at the [Discord Developer Portal](https://discord.com/developers/applications), then:

**Under bot tab:** Allow all three privileged gateway intents. Under bot permissions, check send messages, read message history, use slash commands, manage events. Also copy and save the bot token.

Then go to **OAuth2**.  
**Under OAuth2:** Allow `applications.commands` under **Scopes**. This is important for slash commands.

Use the generated URL to invite the bot to your server.

### 3. Create your `.env` file

Copy `.env.example` to `.env` and fill it in:

```env
TOKEN=your_bot_token

DB_USERNAME=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=your_db_name
```

### 4. Add your server IDs

Replace the values in [`src/mikiri/cogs/ids.py`](src/mikiri/cogs/ids.py) with your own server, channel and role IDs. To copy IDs, enable **Developer Mode** in Discord's advanced settings.

### 5. Create the tables

Create the database in MySQL first (name of the database should be mikiri), then run:

```bash
uv run python -m mikiri.database.models
```

### 6. Run the bot

```bash
uv run mikiri
```

## Purpose

Just a proof of work that I can develop discord bots.

## License

[MIT](LICENSE)
