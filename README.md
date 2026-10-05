# Beautiful Soup Course

A web scraping project built while learning **Beautiful Soup**. The script scrapes Python job listings from TimesJobs and saves only the ones that don't require skills you say you're unfamiliar with. It re-runs every minute so new listings are picked up automatically.

## Table of Contents

- [Features](#features)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Example Output](#example-output)

## Features

- Scrapes Python job listings from [TimesJobs](https://www.timesjobs.com)
- Filters out jobs that require skills you are not familiar with
- Extracts the company name, required skills, and the job link
- Saves each matching job as a text file in the `posts/` folder
- Repeats the search automatically every minute

## How It Works

1. The script asks for a space-separated list of skills you are **not** familiar with (e.g. `django angular`).
2. It downloads the TimesJobs search results page for the keyword `python` using `requests`.
3. It parses the HTML with `BeautifulSoup` (`lxml` parser) and loops over each job listing.
4. For each job it extracts the company name, skills, and link.
5. If none of your unfamiliar skills appear in the job's skills, it saves the job to `posts/<index>.txt`.
6. It waits one minute and repeats.

## Project Structure

```
.
├── main.py        # The scraper
├── home.html      # HTML file used for practice (currently empty)
├── posts/         # Saved job listings (0.txt, 1.txt, ...)
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/sarahmoussaoui/Beautiful-Soup-Course.git
   cd Beautiful-Soup-Course
   ```

2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. Install the dependencies:
   ```bash
   pip install beautifulsoup4 requests lxml
   ```

## Usage

Run the script:

```bash
python main.py
```

When prompted, enter the skills you want to avoid:

```
Put some space-separated skills that u are not familiar with: django angular
```

The script prints each saved file and waits before the next search. Stop it with `Ctrl + C`.

## Example Output

Each file in `posts/` looks like this:

```
Company Name: Surya Informatics Solutions Pvt. Ltd.
Skills: python + web technologies + linux + mobile + mysql + angularjs + javascript
Link: https://www.timesjobs.com/job-detail/...
```



