# Building a Dataset of Dungeons & Dragons Monsters Using an API

## Introduction

Dungeons & Dragons (D&D) is one of the most popular tabletop role-playing games in the world. A central part of the game involves encounters between player characters and monsters, which range from small goblins to powerful dragons. Each monster has various statistics such as hit points, strength, and armor class that determine how difficult it is to defeat.

In Dungeons & Dragons 5th Edition, monsters are assigned a **Challenge Rating (CR)**, which is intended to represent how difficult the monster is for players to fight. However, the relationship between monster statistics and challenge rating is not always obvious.

To explore this question, I created an original dataset of D&D monsters by collecting data from a public API. This project demonstrates how APIs can be used to automatically gather structured data and build datasets that can be used for further analysis.

---

## Motivating Question

The main question that motivated this project was:

**What monster characteristics are most associated with higher challenge ratings in Dungeons & Dragons?**

Monsters have many attributes, including:

- Hit points
- Armor class
- Ability scores (strength, dexterity, etc.)
- Size and creature type

By collecting this information into a single dataset, we can explore patterns in monster design and investigate which features tend to appear in more difficult enemies.

---

## Data Source and Ethics

The data for this project was collected from the **D&D 5e API**, which is a free and open API that provides structured information about monsters, spells, classes, and other game elements.

[D&D 5e API Documentation](https://www.dnd5eapi.co)

Because this API is publicly available and intended for developers to access programmatically, using it to collect data is both **ethical and allowed**. Additionally, my script followed good API practices by making simple requests and not overwhelming the server with excessive traffic.

All requests were made using Python's `requests` library, and the data returned from the API was formatted in JSON, which made it easy to convert into a structured dataset using `pandas`.

---

## Collecting the Data

The data collection process consisted of two main steps.

### Step 1: Retrieve the List of Monsters

The API provides an endpoint that returns a list of all monsters available in the database. Each entry includes the monster name and a URL that can be used to retrieve more detailed information.

Using Python, I sent a request to the endpoint:
https://www.dnd5eapi.co/api/monsters


This returned a list of over **300 monsters**.

### Step 2: Retrieve Detailed Monster Statistics

Each monster has its own endpoint containing detailed statistics such as hit points, ability scores, and challenge rating. My script looped through the list of monsters and made a request for each one to gather its attributes.

The JSON data returned from each request was parsed and stored in a Python dictionary, which was then added to a list. After collecting all monsters, the list was converted into a pandas DataFrame to create the final dataset.

This process allowed me to automatically gather structured data for every monster in the API.

---

## Overview of the Dataset

The final dataset contains:

- **334 observations (monsters)**
- **11 variables (features)**

Each row represents a unique monster, and each column describes one of its characteristics.

### Data Dictionary

| Feature | Description |
|------|------|
| name | Name of the monster |
| challenge_rating | Difficulty level assigned in D&D |
| hit_points | Total health of the monster |
| strength | Strength ability score |
| dexterity | Dexterity ability score |
| constitution | Constitution ability score |
| intelligence | Intelligence ability score |
| wisdom | Wisdom ability score |
| charisma | Charisma ability score |
| size | Physical size category |
| type | Creature type (dragon, undead, beast, etc.) |

Several of these variables are numeric, which makes them useful for statistical analysis and modeling.

---

## Data Cleaning and Transformation

The raw data returned by the API was mostly clean, but a few steps were necessary to prepare the dataset for analysis.

First, I converted the collected JSON objects into a pandas DataFrame so the data could be easily manipulated and analyzed.

Next, I removed duplicate records to ensure that each monster appeared only once in the dataset.

I also checked for missing values in key variables such as challenge rating and hit points. Monsters with missing challenge ratings were removed because that variable is central to the motivating research question.

Finally, the cleaned dataset was exported as a CSV file so that it could be easily used in future analysis or modeling tasks.

---

## Data Quality and Limitations

While the dataset is useful for exploring patterns in monster design, there are several limitations to keep in mind.

First, the dataset only includes monsters that are available through the D&D 5e API. While this includes many monsters from the game, it may not contain every monster ever published.

Second, challenge rating itself is a somewhat subjective measure created by the game designers. Two monsters with the same challenge rating might still behave very differently in actual gameplay.

Finally, some monster features such as special abilities or actions were not included in this dataset, even though they may strongly influence how dangerous a monster is during combat.

Despite these limitations, the dataset provides a strong starting point for analyzing the statistical relationships between monster attributes and difficulty.

---

## Conclusion

In this project, I demonstrated how APIs can be used to build an original dataset by automatically collecting structured data from an online source. Using the D&D 5e API and Python, I created a dataset containing more than 300 monsters and several key statistics describing their characteristics.

This dataset could be used in many future analyses, such as:

- Predicting challenge rating using monster statistics
- Exploring how ability scores relate to monster difficulty
- Comparing monster types and their average power levels

Projects like this highlight how powerful APIs can be for data science, allowing researchers to gather large datasets efficiently and reproducibly.

---

## Resources

[D&D 5e API Documentation](https://www.dnd5eapi.co)

**Project GitHub Repository:**  
https://github.com/Trent-Peterson/DnD_Monsters