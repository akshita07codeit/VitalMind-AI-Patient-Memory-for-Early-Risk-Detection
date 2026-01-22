# Patient Risk Memory Agent

Patient Risk Memory Agent is an AI-based system that stores and analyzes patient medical history over time.  
It uses semantic search to understand medical text and generates risk-based recommendations from past patient records.

This project was built as part of the Convolve 4.0 Hackathon to demonstrate how vector databases and AI memory can support clinical decision-making.

---

## Problem Statement

Patient medical data is often unstructured and spread across multiple records.  
This makes it difficult to quickly understand patient history and assess risk.

This system creates a long-term memory for each patient, allowing semantic search across symptoms, lab reports, and diagnoses.

---

## Features

- Stores patient medical events such as symptoms, lab reports, and diagnoses  
- Performs semantic search using vector embeddings  
- Calculates total patient risk based on severity  
- Generates simple, explainable recommendations  
- Backend exposed as a REST API  
- Simple web-based frontend  
- Secure handling of API keys using environment variables  

---

## Project Structure

