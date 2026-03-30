# NUTRISCAN-HOSTEL-MEAL-PLANNER# 🍱 
NutriScan: Hostel Meal Planner

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📖 Overview
**NutriScan** is a dynamic, Python-based CLI (Command Line Interface) tool designed to solve a common problem for college hostellers: navigating the mess menu to hit personal fitness and nutrition goals. 

Built specifically around the **VIT Bhopal Safal Mess menu**, NutriScan calculates your maintenance calories (TDEE) and cross-references them with the real-time daily mess menu. It then tells you exactly how much of each dish you should eat to maintain, lose, or gain weight, converting abstract numbers into actionable "Hostel Hacks" (like spoons, katoris, and rotis).

## ✨ Features
* **Real-Time Menu Sync:** Automatically detects the current day using your system's clock and loads the correct daily menu.
* **Smart BMR & TDEE Calculator:** Uses the industry-standard Mifflin-St Jeor Equation to calculate your daily caloric needs based on age, gender, height, weight, and activity level.
* **Automated Portion Control:** Divides your daily calorie target across Breakfast, Lunch, Snacks, and Dinner, calculating the exact grams required for each mess item.
* **Practical Hostel Hacks:** Translates raw gram measurements into realistic visual serving sizes since digital scales aren't allowed in the mess line.

## 🚀 Getting Started

### Prerequisites
You only need Python installed on your system. This project uses standard Python libraries, so there are no external dependencies or `pip install` commands required.
* Python 3.8 or higher

### Installation
1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/yourusername/NutriScan.git](https://github.com/yourusername/NutriScan.git)
