# User Generator

A simple tool to generate **millions of fake users** for testing databases, benchmarks, or large-scale applications.  
Built with **Python, Faker, and Docker**.

## Features

- Generate up to **2M users** (configurable).
- Parallel processing with `multiprocessing`.
- Export data to a CSV file (`users.csv`).
- Realistic data: name, email, age, country.

## Tech Stack

- Python 3.10
- Faker
- Multiprocessing
- Docker & Docker Compose

## Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/SebastianAguilera/user_generator.git
   cd user-generator
   ```
2. Build and run the container:
   ```bash
   docker-compose up --build
   ```
3. The generated file will appear as users.csv in your host machine.
