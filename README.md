# SocialSphere

## Overview
SocialSphere is a modern, full-stack social media platform built with Django and vanilla JavaScript. It provides a clean, responsive, and intuitive interface for users to connect, share their thoughts, and engage with content globally. 

The project solves the need for a simplified social networking experience that focuses on meaningful interactions, offering core features like posting, commenting, and following without the clutter of algorithmic feeds.

## Features
- **User Authentication:** Secure registration, login, and logout.
- **Content Creation:** Create, edit, and delete posts with optional image uploads.
- **Engagement:** Like and unlike posts, and participate in comment threads.
- **Social Graph:** Follow and unfollow users to curate your feed.
- **Profiles:** Customizable user profiles with avatars, bios, and banners.
- **Discovery:** Smart search functionality to find users and posts.
- **Responsive Design:** A seamless experience across mobile, tablet, and desktop devices.
- **Modern Aesthetics:** Features a Neo-Brutalism design system with smooth scroll animations.

## Tech Stack
- **Frontend:** HTML5, CSS3 (Neo-Brutalism Theme), Vanilla JavaScript (ES6)
- **Backend:** Django 5, Python 3
- **Database:** PostgreSQL (Production), SQLite (Development)
- **Deployment:** Render
- **Assets:** Lucide Icons, Google Fonts (Inter)

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/SocialSphere.git
cd SocialSphere
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup environment variables
```bash
cp .env.example .env
```
*(Make sure to update `.env` with your local database and secret key settings if necessary).*

### 5. Run database migrations
```bash
python manage.py migrate
```

### 6. Start the development server
```bash
python manage.py runserver
```

## Usage
1. Open your browser and navigate to `http://127.0.0.1:8000/`.
2. Click **Sign Up** to create a new account.
3. Once logged in, use the quick post card on the home feed to share your first post.
4. Use the search bar to find other users, visit their profiles, and click **Follow** to see their posts in your feed.
5. Engage with posts by clicking the heart icon to like or the message icon to leave a comment.
6. Access settings from the navbar to customize your profile avatar and bio.

## Project Structure
- `accounts/` - User authentication, profile management, and settings
- `posts/` - Core CRUD operations for user posts and home feed
- `comments/` - Comment system and interaction logic
- `likes/` - Like and unlike functionality for posts
- `followers/` - Follow/unfollow system and social graph
- `core/` - Landing page, search functionality, legal pages, and error handling
- `static/` - CSS stylesheets, JavaScript files, and static images
- `templates/` - Django HTML templates organized by app
- `config/` - Django project configuration and root URL routing

## Configuration
The project uses environment variables for configuration. Create a `.env` file in the root directory with the following variables:
- `SECRET_KEY`: Django secret key (Required)
- `DEBUG`: Set to `True` for development, `False` for production
- `DATABASE_URL`: Required for production PostgreSQL database
- `ALLOWED_HOSTS`: Comma-separated list of allowed domains

## Future Improvements
- Implement real-time notifications and chat utilizing WebSockets (Django Channels).
- Add support for video and multiple image uploads per post.
- Implement an algorithmic "For You" feed recommendation system.
- Dockerize the application for streamlined development and deployment.
- Integrate Celery and Redis for asynchronous task processing.

## License
This project is licensed under the MIT License.
