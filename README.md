🌌 Planetary Discoveries & Space Information Dashboard

A fully interactive and visually engaging Planetary Dashboard designed to explore celestial objects, view facts, search planets, and test knowledge through quizzes.
This project blends frontend development, animations, API/data handling, and UI design to create an educative and immersive space-exploration experience.

🚀 Features
🔭 1. Planet Search System

Search for any planet or celestial object.

Displays high-quality images, key facts, and details.

Includes direct access to verified sources such as Wikipedia.

🪐 2. Planetary Explorer (100+ Celestial Bodies)

Scrollable, categorized list of planets, moons, dwarf planets, stars, and other objects.

Each item opens a detailed information card with data such as:

Mass

Radius

Distance from Sun

Atmospheric details

Discovery information

🧠 3. Space Quiz Module

10–15 interactive questions.

Auto-advances when the correct answer is selected.

Score tracking and final summary screen.

Designed to improve learning engagement.

🎨 UI & Design Highlights

Centered layout with balanced spacing and easy navigation.

Animated transitions for cards and buttons.

Clean, bright colors with modern typography.

Fully responsive design for desktop and mobile use.

Well-structured sections with visually appealing elements.

🛠️ Tech Stack

HTML, CSS, JavaScript

Animations: CSS animations & optional GSAP

Data: Local JSON file + optional API integration

Design Tools: Figma (optional)

Icons: FontAwesome / Custom SVGs

📁 Project Structure
planetary-dashboard/
│
├── index.html
├── style.css
├── script.js
│
├── /data
│   └── celestial_objects.json
│
├── /images
│   └── (planet images)
│
└── /quiz
    └── quizQuestions.js

⚙️ How It Works

Search System

Takes input → Filters data → Displays result card.

Planetary Explorer

Loads the JSON dataset and generates 100+ object cards dynamically.

Quiz Engine

Fetches questions → Displays options → Checks correctness → Auto-moves to next question.

Animations

Cards fade/scale in.

Buttons have hover animations.

Sections slide in smoothly for better user experience.

📚 Learning & Skills Demonstrated

Data handling and structuring with JSON.

DOM manipulation and dynamic content rendering.

Responsive, modern UI/UX design.

Event handling for quiz logic and search functionality.

Code organization and clean functional structure.

🔮 Future Enhancements

API integration with NASA or SpaceX data.

3D planet rotation using Three.js.

User login → Quiz history tracking.

Add constellations and exoplanet explorer.
