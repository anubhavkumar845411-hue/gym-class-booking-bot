# 🏋️ Gym Class Booking Bot

A Python automation bot built with Selenium that automatically logs into a gym portal, searches for available classes, and books or joins waitlists based on the user's preferred day and time.

## 🚀 Features

* 🔐 Secure login using environment variables (`.env`)
* 📅 Search classes by day
* ⏰ Search classes by time
* ✅ Automatically book available classes
* 📝 Automatically join waitlists when classes are full
* 🔍 Detect already booked or waitlisted classes
* 📊 Display a booking summary after execution

## 🛠️ Technologies Used

* Python 3
* Selenium WebDriver
* ChromeDriver
* Python Dotenv

## 📂 Project Structure

```bash
gym-class-booking-bot/
│
├── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/gym-class-booking-bot.git
```

2. Navigate to the project directory:

```bash
cd gym-class-booking-bot
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GYM_EMAIL=your_email
GYM_PASSWORD=your_password
GYM_URL=https://appbrewery.github.io/gym/
```

## ▶️ Usage

Run the program:

```bash
python main.py
```

Example:

```text
Enter the day: Thu
Enter time (e.g. 7:00 AM or 6:00 PM): 7:00 AM
```

## 📸 Example Output

```text
✅ Login Successful!
Class Schedule (Today: 6/17/2026)

✓ Booked: Thu 7:00 AM

--- BOOKING SUMMARY ---
Classes booked: 1
Waitlists joined: 0
Already booked/waitlisted: 0
Total classes processed: 1
```

## 🎯 Skills Demonstrated

* Selenium Automation
* Browser Automation
* Environment Variable Management
* Python Programming
* HTML Element Inspection
* Dynamic Web Interaction
* WebDriverWait & Expected Conditions
* Automation Testing Concepts

## 📌 Future Improvements

* Add automatic booking for multiple classes
* Add logging functionality
* Add email notifications
* Improve exception handling
* Convert project into an object-oriented design

## 👨‍💻 Author

Anubhav Kumar

Computer Science Student | Python Developer | Automation Enthusiast
