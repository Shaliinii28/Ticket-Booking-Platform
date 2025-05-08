# Ticket Booking Platform

## Project Overview

The **Ticket Booking Platform** is a web-based application designed to streamline the process of booking movie tickets online. It provides a user-friendly interface for movie enthusiasts to browse movies, check showtimes, select seats, and make secure payments. The platform includes separate user and admin sections, with features like real-time movie listings, analytics for admins, and dynamic pricing based on demand and timing.

This project was developed as a mini-project by **Maitry Sharma**, **Birashalynee Suthahar**, and **Jeswin Roy Mathew** in partial fulfillment of the requirements for the Bachelor of Technology in Computer Science and Engineering at Cochin University of Science and Technology in 2023.

## Features

### User Features

- **User Registration & Authentication**: Users can sign up, log in, and manage their profiles.
- **Movie Search & Booking**: Search movies by genre, location, or date, and book tickets with seat selection.
- **Booking Management**: View booking history, print tickets, and cancel bookings (subject to cinema policies).
- **Secure Payments**: Integrated secure payment gateway with encryption for safe transactions.
- **Personalized Experience**: Store preferences and receive movie recommendations based on past bookings.

### Admin Features

- **Admin Login**: Separate login for administrators with CRUD (Create, Read, Update, Delete) operations.
- **Venue & Show Management**: Add, edit, or remove venues and shows, including details like capacity, pricing, and showtimes.
- **Analytics Dashboard**: View engagement reports (e.g., ticket sales, venue performance) using charts generated with Matplotlib.
- **Dynamic Pricing**: Adjust ticket prices based on time of day or show popularity.
- **Database Access**: Full control over the platform's SQLite database.

## Technologies Used

- **Frontend**:
  - HTML
  - CSS
  - JavaScript
  - Bootstrap
- **Backend**:
  - Python
  - Flask (web framework)
- **Database**:
  - SQLite
- **Security**:
  - Flask-Bcrypt (password encryption)
- **Analytics**:
  - Matplotlib (for generating charts)
- **Image Processing**:
  - PIL (Python Imaging Library)

## Installation

To run the project locally, follow these steps:

1. **Clone the Repository**:

   ```bash
   git clone https://github.com/your-username/ticket-booking-platform.git
   cd ticket-booking-platform
   ```

2. **Set Up a Virtual Environment**:

   ```bash
   python -m venv flask-env
   ```

3. **Activate the Virtual Environment**:

   - On Windows:

     ```bash
     flask-env\Scripts\activate
     ```
   - On macOS/Linux:

     ```bash
     source flask-env/bin/activate
     ```

4. **Install Dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Application**:

   ```bash
   python main.py
   ```

6. **Access the Platform**: Open a browser and navigate to `http://localhost:5000`.

## Project Structure

```
ticket-booking-platform/
│
├── flask-env/              # Virtual environment
├── package/                # Flask routes and API logic
├── static/                 # CSS, JavaScript, and static assets
├── templates/              # HTML templates
├── database.sqlite3        # SQLite database
├── main.py                 # Main application file
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## Database Schema

The platform uses an SQLite database with the following key tables:

- **user**: Stores user details (user_id, email, name, password, etc.).
- **movie**: Stores movie details (movie_id, name, rating, language, etc.).
- **venue**: Stores venue details (venue_id, name, city, capacity, etc.).
- **show**: Stores show details (show_id, movie_id, start_time, price, etc.).
- **booking**: Stores booking details (booking_id, user_id, show_id, ticket_qty).
- **movie_ratings**: Stores user ratings for movies.
- **venue_ratings**: Stores user ratings for venues.
- **sqlite_sequence**: Tracks auto-incremented IDs.

For a detailed schema, refer to the project report (Section 4.4).

## Usage

- **Users**:
  - Register or log in to browse movies, select showtimes, choose seats, and book tickets.
  - View booking history and manage account details.
- **Admins**:
  - Log in to manage movies, venues, and shows.
  - Access the analytics dashboard to view revenue and engagement reports.
  - Use CRUD operations to update the database.

## Testing

The project underwent rigorous testing, including:

- **Unit Testing**: Tested individual modules (e.g., user authentication, seat selection).
- **Integration Testing**: Verified interactions between modules (e.g., booking and payment).
- **System Testing**: Ensured overall functionality and performance.
- **Performance Testing**: Evaluated scalability under high user loads.
- **Security Testing**: Checked for vulnerabilities like SQL injection and XSS.
- **Usability Testing**: Gathered user feedback on interface and navigation.

## Future Enhancements

- Develop a mobile app for Android and iOS.
- Add real-time seat availability updates.
- Implement user reviews and ratings for movies and venues.
- Introduce personalized movie recommendations.
- Integrate with social media for sharing bookings.
- Add a loyalty program for frequent users.
- Support multiple languages.
- Ensure continuous maintenance and updates.

## References

- Flask Tutorial
- DigitalOcean: Flask Web Application
- Python Virtual Environment
- Matplotlib Introduction
- Visual Paradigm: Use Case Diagram
- SmartDraw: Diagrams
- Online Gantt

## License

This project is licensed under the MIT License. See the LICENSE file for details.