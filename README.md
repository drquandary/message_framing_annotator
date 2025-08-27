# Message Framing Annotator

## Overview
This annotator uses language models to score messages on framing, emotion, and efficacy. It includes inter-rater reliability tools.

## Setup
Install dependencies using:

```bash
pip install -r requirements.txt
```

Run the development server with:

```bash
uvicorn app.main:app --reload
```

## Test Data
A sample dataset is provided in the `data` folder to help you get started with input formats. You can replace it with your own data.