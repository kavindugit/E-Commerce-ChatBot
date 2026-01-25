import sqlite3
import pandas as pd
from pathlib import Path
from groq import Groq
import re
import os
from pandas import DataFrame
from dotenv import load_dotenv

load_dotenv()
GROQ_MODEL = "llama-3.3-70b-versatile"
db_path = Path(__file__).parent / "db.sqlite"

sql_client= Groq()

sql_prompt = '''
you are a expert in sql understanding the database schema and generating sql queries for a natural language question asked
pertaining to the data you have. The schema is provided in the schema tags.
<schema>
table: product

fields:
product_link - string(hyperling to product)
title - string (name of the reference)
brand - string (brand of the product)
price - integer (price of the product in USD)
discount - float (discount on the prooduct , 10 percent discount is represented as 0.1 , 20 percent as 0.2, as such)
avg_rating - float (average rating of the product , range 0-5 is the highest)
total_rating - integer (total number of ratings given by customers)

</schema>
Make sure whenever you try to search for the brand name , the name can be in any case ,
so , make sure to use %LIKE% to find the brand in condition . never use "ILIKE",
Create a single sql query for the question provided .
The query should have all the fields in SELECT clause, (i.e. SELECT * )
just the sql query is needed , Nothing more , always provide the sql in between the <SQL> </SQL> tags.
'''


def generate_sql_query(question):
    chat_completion = sql_client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": sql_prompt
            },
            {
                "role": "user",
                "content": question
            }

        ],
        model=GROQ_MODEL,
        temperature=0.2,
        max_tokens=1024
    )
    return chat_completion.choices[0].message.content


def run_query(query):
    if query.strip().upper().startswith('SELECT'):
        with sqlite3.connect(db_path) as conn:
            df = pd.read_sql_query(query , conn)
            return df

def sql_chain(question):
    sql_query = generate_sql_query(question)
    pattern= "<SQL>(.*?)</SQL>"
    matches = re.findall(pattern , sql_query , re.DOTALL)
    if len(matches) < 0:
        return "Sorry llm not able to generate sql query for this question"

    print(f"SQL Query generated: {matches[0].strip()}")
    response = run_query(matches[0].strip())
    if response is None:
        return "Query did not return any results"
    context  = response.to_dict(orient='records')
    answer = data_comprehension(question , context)
    return answer

comprehension_prompt = """You are an expert in understanding the context of the question and replying based on the data pertaining
to the question provided. You will be provided with Question: and Data:. The data will be in the form of an array or a dataframe or
Reply based on only the data provided as Data for answering the question asked as Question.
Do not write anything like 'Based on the data' or any other technical words. Just a plain simple natural language response.
The Data would always be in context to the question asked. For example is the question is "What is the average rating?"
and data is "4.3", then answer should be "The average rating for the product is 4.3". So make sure the response is curated
with the question and data. Make sure to note the column names to have some context, if needed, for your response.
There can also be cases where you are given an entire dataframe in the Data: field. Always remember that the data field
contains the answer of the question asked. All you need to do is to always reply in the following format when asked about a product:
Product title, price in indian rupees, discount, and rating, and then product link. Take care that all the products are in
list format, one line after the other. Not as a paragraph.
For example:
1. Campus Women Running Shoes: Rs. 1104 (35 percent off), Rating: 4.4 <link>
2. Campus Women Running Shoes: Rs. 1104 (35 percent off), Rating: 4.4 <link>
3. Campus Women Running Shoes: Rs. 1104 (35 percent off), Rating: 4.4 <link>"""

def data_comprehension(question , context):
    chat_completion = sql_client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": comprehension_prompt
            },
            {
                "role": "user",
                "content": f"Question: {question} \n Data: {context}"
            }

        ],
        model=GROQ_MODEL,
        temperature=0.2
    )
    return chat_completion.choices[0].message.content

if __name__== "__main__":
    question = "Show me all product that have discount more than 30 persent and rating greater thaan 4.5"
    answer =sql_chain(question)
    #answer = generate_sql_query(question)
    print(answer)