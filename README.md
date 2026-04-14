# 📄 Document Comparator using FLAN-T5

## Overview

This project is an AI-powered **Document Comparison System** that analyzes two input texts and generates:

*  Summaries of both documents
*  Similarities
*  Differences
*  Key insights
*  Final conclusion

The system uses the **FLAN-T5 transformer model** to perform instruction-based text generation.

---

## Problem Statement

The goal of this project is to build a system that can:

> Compare two documents intelligently and provide structured insights using modern NLP techniques.

This simulates real-world use cases like:

* Comparing reports
* Analyzing articles
* Reviewing documents

---

## Approach

The system follows a **modular architecture**:

1. **Input Layer**

   * User enters two documents via CLI

2. **Prompt Engineering**

   * Different prompts are generated for:

     * Summarization
     * Similarities
     * Differences
     * Insights
     * Conclusion

3. **Model Processing**

   * Uses FLAN-T5 (instruction-tuned model)
   * Converts text → tokens → generates output → decodes text

4. **Output Layer**

   * Structured results displayed in terminal

---

## Model Used

We used **FLAN-T5 (google/flan-t5-base)**

### Why FLAN-T5?

* Instruction-tuned (understands prompts like “summarize”, “compare”)
* Better than basic text generation models for structured tasks
* Suitable for NLP applications like summarization and reasoning

---

## ⚠️ Difficulties Faced

### 1. Transformers Pipeline Compatibility Issue

* `"text2text-generation"` task was not supported in the current environment

**Resolution:**

* Switched from `pipeline()` to direct model usage using:

  * `AutoTokenizer`
  * `AutoModelForSeq2SeqLM`

---

### 2. Environment & Dependency Issues

* Version mismatches between Python and transformers
* Required proper setup of virtual environment

**Resolution:**

* Created isolated virtual environment
* Installed compatible dependencies

---

### 3. Module Import & Project Structure Issues

* Errors with imports across modules

**Resolution:**

* Fixed project structure
* Used proper module-based execution (`python -m`)

---

### 4. Caching Issues (`__pycache__`)

* Updated code was not reflecting during execution

**Resolution:**

* Cleared cache and forced fresh execution

---

## 📊 Results & Observations

The system is able to:

* Generate summaries of both documents
* Perform basic comparison tasks
* Produce structured output for multiple comparison categories

### ⚠️ Limitations Observed

* Outputs for **similarities, differences, insights, and conclusion** are sometimes:

  * Too short
  * Generic (e.g., single letters like "A" or "B")
  * Lacking detailed reasoning

### Reason

This is due to:

* Basic prompt design
* Default generation settings
* Lack of structured constraints on the model

---

## Learnings

* Importance of **prompt engineering** in NLP systems
* Difference between:

  * High-level pipelines
  * Low-level model usage
* Real-world debugging:

  * Import errors
  * Dependency issues
  * Encoding and caching problems
* Building modular and scalable AI systems

---

## Installation & Setup

### 1. Clone Repository

```bash
git clone <https://github.com/manviee/document-comparator.git>
cd document-comparator
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\Activate
```

---

### 3. Install Dependencies

```bash
pip install transformers torch sentencepiece pyyaml
```

---

### 4. Run the Project

```bash
python -m app.main
```

---

## Example Usage

```
Enter Document A:
AI is used in healthcare...

Enter Document B:
AI is used in finance...
```

---

## 📁 Project Structure

```
app/
 ├── core/
 │   ├── comparator.py
 │   ├── pipeline.py
 │   ├── prompts.py
 │
 ├── utils/
 │   ├── logger.py
 │
 ├── main.py

config/
 ├── config_loader.py
 ├── settings.yaml
```

---

## Future Improvements

* Improve prompt engineering for better output quality
* Add structured output formatting
* Fine-tune generation parameters (beam search, min length, etc.)
* Add web interface (Streamlit / Flask)
* Support PDF/document upload

---

## Conclusion

This project demonstrates how transformer models like FLAN-T5 can be used to build modular NLP systems. While the system works end-to-end, improving prompt design and generation strategies is key to achieving higher-quality outputs.

---

## 👨‍💻 Author

Manvi Aggarwal
GitHub: https://github.com/manviee

---
