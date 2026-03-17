import pandas as pd
from pandasql import sqldf
import openai
from config import OPENAI_API_KEY,API_TYPE,API_BASE,API_VERSION
import re
from greetings import is_greeting

import random
import time


# initialize openai API credentials and details
openai.api_key = OPENAI_API_KEY
openai.api_type = API_TYPE
openai.api_base = API_BASE
openai.api_version = API_VERSION



class Table_QA:
  
    def __init__(self, engine="dev-2", temperature=0, max_tokens=2048, n=1):
        """
        Initializes parameters and adds default values.
        """
        self.instructions = f"Given an input question, respond with proper SQLite Query as per the schema provided and consider nth Order as nth row. For example, first order will return values from all the columns of first row and so on. Also distinguish carefully between states and districts in india. If list of something(like devices) is used give only the unique names."
        self.data_schema = "We have three tables, The first table is aggregated_transaction_type_data table which has columns: States(str), Transaction_Year(int), Quarters(int),  Transaction_Type(str), Transaction_Count(int), Transaction_Amount(float)., in which Transaction type has unique values as recharge & bill payments, peer-to-peer payments, merchant payments, financial Services, Others.\
        The second table is aggregated_transaction_device_data table which has columns: States(str), Transaction_Year(int), Quarters(int), Device_Brand(str), Device_Transaction_count(int), Device_Transaction_Percentage(float) \
        and The third table is top_transaction_data table which has columns: States(str), Transaction_Year(int), Quarters(int), District(str), RegisteredUsers(int), Transaction_Type(str), Transaction_Count(int), Transaction_Amount(float)"
        self.prompt2 = "Generate a natural language answer for the following SQL query and tabular answer by considering transaction amount in rupees and if the dictionary is given and the value is only needed then give only that :\n\n"
        self.engine = engine
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.n = n



    def get_data(self):
        """
        Loads the tabular data for question answering in natural language.
        """        
        aggregated_transaction_type_data = pd.read_csv('agg_tran.csv')
        aggregated_transaction_device_data = pd.read_csv('aggregate_user.csv')
        top_transaction_data = pd.read_csv('Top_Final.csv')

        
        return aggregated_transaction_type_data, aggregated_transaction_device_data, top_transaction_data

    def craft_qa_prompt1(self, input_query: str) -> str:
        """
        Creates the first prompt and calls the API to generate SQL query from natural language query.
        """
        prompt = f"Instructions: {self.instructions}\n{self.data_schema}\nInput: {input_query}, consider all the column values are in lowercase."
        for delay_secs in (2**x for x in range(0,6)):
            try:
                response = openai.Completion.create(
                  engine="dev-2",
                  prompt=prompt,
                  max_tokens=self.max_tokens,
                  n=self.n,
                  stop=None,
                  temperature=self.temperature
                )
            except Exception as e:
                randomness_collision_avoidance = random.randint(0, 1000) / 1000.0
                sleep_dur = delay_secs + randomness_collision_avoidance
                print(f'Error: {e}. retrying in {round(sleep_dur, 2 )} seconds.')
                time.sleep(sleep_dur)
                continue
        sql_query = response["choices"][0]["text"].strip()  
        return sql_query  

    def remove_ambiguity(self, sql_query: str, input_query: str) -> str:
        """
        Removes ambiguities from generated SQL queries.
        """
        sql_query = sql_query.replace('\n', ' ')
        match = re.search(r"(?i)\bSELECT\b", sql_query)
        if match:
            sql_query = sql_query[match.start():]
            print(sql_query)
            return sql_query


    def craft_qa_prompt2(self, sql_query: str, table_answer: pd.DataFrame, input_query: str) -> str:
        """
        Creates the second prompt and calls the API to generate natural language response from tabular response.
        """
        prompt = (self.prompt2 +
                f"SQL Query: {sql_query}\n"
                "Tabular Answer:\n"
                f"{table_answer}\n"
                "Question:\n"
                f"{input_query}\n"
                "Answer:\n")
        for delay_secs in (2**x for x in range(0,6)):
            try:
                response = openai.Completion.create(
                    engine="dev-2",
                    prompt=prompt,
                    temperature=self.temperature,
                    max_tokens=self.max_tokens,
                    n=self.n,
                )
            except Exception as e:
                randomness_collision_avoidance = random.randint(0, 1000) / 1000.0
                sleep_dur = delay_secs + randomness_collision_avoidance
                print(f'Error: {e}. retrying in {round(sleep_dur, 2 )} seconds.')
                time.sleep(sleep_dur)
                continue
        return response
    
    
    def respond_to_query(self, input_query: str) -> str:
        """
        Responds to an input query with a natural language answer.
        """
        api_type = "azure"
        api_key = "9fcf6b05a5a44a4ebbf4daa0979eae1e"
        api_base = "https://abcd-ct.openai.azure.com/"
        api_version_prev = "2023-03-15-preview"
        
        openai.api_key = api_key
        openai.api_type = api_type
        openai.api_base = api_base
        openai.api_version = api_version_prev
        
        if is_greeting(input_query.lower()):
            response = openai.ChatCompletion.create(engine='moe',
                                                temperature=0.7,
                                                top_p = 0.95,
                                                messages=[{"role": "system", "content": "You are an AI bot.If you are being greeted then greet back."},
                                                        { "role": "user", "content": input_query}])

            ans = response['choices'][0]['message']["content"]
            output_text = {"text" : ans} 
            return output_text
        else:
            try:
                aggregated_transaction_type_data, aggregated_transaction_device_data, top_transaction_data = self.get_data()
                sql_query = self.craft_qa_prompt1(input_query)
                sql_query = self.remove_ambiguity(sql_query, input_query)
                output=sqldf(sql_query)
                if output.shape[0]>10:
        #             x = output.to_dict('records')
        #             html_ans = self.craft_html(x)
        #             return html_ans
        #             df = pd.DataFrame(output)
                    x = output.to_dict('records')
                    output_dict = {"table" : x}
                    return output_dict
                else:
                    table_answer = output.to_string(index=False)
                    response = self.craft_qa_prompt2(sql_query, table_answer, input_query)
                    final_response = response.choices[0].text
                    output_text = {"text" : final_response} 
                    return output_text
            except Exception as e:
                print(e)
            

    def tableqa_driver(self,input_query):
        return self.respond_to_query(input_query)
    