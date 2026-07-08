# Interactive Interview Prep Portal

An interactive web application built with **Flask**, **HTML**, **CSS**, and **JavaScript** that transforms structured interview preparation PDFs into a searchable, dynamic learning platform.

Instead of reading lengthy PDF documents, users can browse interview questions, search topics instantly, read explanations, explore code examples, and navigate through interview concepts using a modern web interface.

> 🚧 **Project Status:** Work in Progress

---

# 🚀 Project Overview

Interactive Interview Prep Portal is designed to improve the interview preparation experience by automatically extracting structured content from PDF documents and presenting it through a responsive web application.

The application parses interview PDFs, extracts multiple sections using regular expressions, and exposes the data through a Flask backend. The frontend dynamically renders the content, making interview preparation significantly easier than traditional document reading.

---

# ✨ Features

- PDF-based interview question extraction
- Automatic content parsing
- Interactive web interface
- Live search functionality
- Sidebar navigation
- Dynamic question loading
- REST API backend
- Code example rendering
- Interview tips section
- Prompt & Output examples
- Related topics
- Reference links
- Responsive design
- Modern UI

---

# 🏗 Architecture

```
Interview PDF
      │
      ▼
PDF Processing (pdfplumber)
      │
      ▼
Regex Parser
      │
      ▼
Structured Question Data
      │
      ▼
Flask Backend
      │
      ▼
REST API
      │
      ▼
JavaScript Frontend
      │
      ▼
Interactive Learning Portal
```

---

# 🛠 Technologies Used

### Backend

- Python
- Flask
- PDFPlumber
- Regular Expressions (Regex)

### Frontend

- HTML5
- CSS3
- JavaScript
- Fetch API

---

# 📂 Project Structure

```text
interactive-interview-prep-portal/
│
├── app.py
├── interview_questions.pdf
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── requirements.txt
├── .gitignore
└── README.md
```
# 📄 Supported PDF Format

The application reads interview questions from a structured PDF document and automatically converts the content into an interactive learning portal.

Each interview question should follow a consistent format so the parser can correctly identify and extract different sections.

### Example PDF Structure

```text
Question:
What is Dependency Injection?

Answer:
Dependency Injection is a design pattern...

Example:
Spring Boot uses constructor injection...

Prompt:
Explain Dependency Injection with an example.

Output:
Dependency Injection improves modularity...

Code Example:
public class Service {
    ...
}

Interview Tip:
Focus on constructor injection and inversion of control.

Reference:
https://...

Learn More:
Spring Framework Documentation

Related Topics:
IoC Container
Spring Beans
Bean Lifecycle
```

The parser automatically detects and extracts these sections using regular expressions and converts them into structured data for the web application.

---

## 📑 Supported Sections

The parser currently recognizes the following sections:

- Question
- Answer
- Example
- Prompt
- Output
- Code Example
- Interview Tip
- Reference
- Learn More
- Related Topics

If a section is not present in the PDF, the application gracefully skips it while processing the remaining content.

---

## 🔄 Processing Workflow

```
Interview PDF
      │
      ▼
Read PDF (pdfplumber)
      │
      ▼
Extract Text
      │
      ▼
Regex Pattern Matching
      │
      ▼
Structured Question Objects
      │
      ▼
Flask REST API
      │
      ▼
Interactive Web Interface
```

This approach allows the application to convert static interview documents into an interactive, searchable, and user-friendly learning platform without requiring a database.
---

# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/prathameshkhedkar50-arch/interactive-interview-prep-portal.git
```

Move into the project

```bash
cd interactive-interview-prep-portal
```

Create a virtual environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Running the Application

Start the Flask server

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

# 🌐 API Endpoints

### Get All Questions

```
GET /api/questions
```

Returns all available interview questions.

---

### Get Question Details

```
GET /api/question/<id>
```

Returns the complete details of a selected question.

---

# 📚 Learning Outcomes

This project demonstrates practical experience with:

- Flask Web Development
- REST API Development
- PDF Processing
- Regex Pattern Matching
- Data Extraction
- JavaScript Fetch API
- Dynamic UI Rendering
- Frontend & Backend Integration
- Responsive Web Design
- File Processing

---

# 🔮 Future Improvements

- Multiple PDF support
- Authentication
- Bookmark questions
- Difficulty filtering
- Topic categorization
- AI-powered interview assistant
- Quiz mode
- Dark mode
- Export notes
- Admin panel

---

# 📜 License

MIT License

---

# 👨‍💻 Author

**Prathamesh Khedkar**

---

⭐ This project is currently under active development and new features will continue to be added.