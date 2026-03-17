🚀 NL2SQL-LLM-Analytics

An end-to-end Generative AI pipeline that enables conversational analytics on structured datasets by converting natural language questions into executable SQL queries using Large Language Models.

This project demonstrates how LLMs can be used to build chat-based Business Intelligence systems, allowing users to explore data without writing SQL.

⭐ Overview

Modern analytics systems require technical expertise to query data.
This project solves that problem by enabling users to interact with structured datasets using natural language.

The system automatically:

Understands user intent

Generates SQL queries using LLM

Executes queries on dataset

Returns insights in conversational format

This showcases real-world GenAI application development for Data Science / Analytics / BI Copilot use cases.

🏗️ Architecture
User Question (Natural Language)
            ↓
      Prompt Engineering Layer
            ↓
         LLM (OpenAI / Azure OpenAI)
            ↓
     SQL Query Generation (NL → SQL)
            ↓
        Query Execution Engine
      (SQLite / pandas / pandasql)
            ↓
        Result Processing Layer
            ↓
     Conversational Insight Response
🔄 End-to-End Flow

User asks a question in natural language
Example:
“Which state had the highest transaction amount in 2023?”

System prepares structured prompt including:

Table schema

Column descriptions

Query instructions

LLM generates SQL query

Query is executed on dataset using:

pandas

pandasql / sqlite

Results are processed and returned as:

Tabular output

Analytical insight

Conversational response

✨ Features

✅ Natural Language → SQL conversion using LLM
✅ Conversational analytics capability
✅ Schema-aware prompt engineering
✅ Lightweight local query execution engine
✅ Modular pipeline design
✅ Easily extensible to new datasets
✅ Suitable for BI Copilot / Chat Analytics use cases
✅ Demonstrates real GenAI system design principles

🧠 Example Queries

“Show top 5 states by transaction volume”

“Compare transaction growth between 2022 and 2023”

“Which district has lowest average transaction value?”

“Give total transactions by category”

🛠️ Tech Stack
Component	Technology
LLM	OpenAI / Azure OpenAI
Language	Python
Data Processing	pandas
Query Execution	pandasql / SQLite
Prompt Engineering	Custom structured prompts
Analytics Layer	Python computation pipeline
UI (optional extension)	Streamlit / FastAPI
📂 Project Structure
NL2SQL-LLM-Analytics/
│
├── data/
│   └── transactions.csv
│
├── src/
│   ├── nl2sql_pipeline.py
│   ├── llm_query_engine.py
│   ├── prompt_builder.py
│   ├── query_executor.py
│
├── app/
│   └── analytics_chat_app.py
│
├── requirements.txt
└── README.md
📸 Screenshots
🔹 Conversational Query Example
User: Show top 5 states by transaction amount

System Generated SQL:
SELECT state, SUM(amount) 
FROM transactions 
GROUP BY state 
ORDER BY SUM(amount) DESC 
LIMIT 5;
🔹 Result Output
State	Transaction Amount
Karnataka	XXXXX
Maharashtra	XXXXX
Tamil Nadu	XXXXX

(You can later replace this with actual screenshot image)

🚀 Future Enhancements

Add vector database for semantic schema search

Multi-table join handling

Chart / visualization generation

Deployment using FastAPI + Docker

Azure OpenAI integration

Role-based analytics access

Real-time database querying

🎯 Use Cases

BI Copilot systems

Conversational dashboards

Analytics chatbots

Data democratization tools

Decision support assistants

👨‍💻 Author

This project was developed as a demonstration of Generative AI application engineering, showcasing practical skills in:

LLM orchestration

Prompt engineering

Data analytics pipelines

Production-style modular system design
