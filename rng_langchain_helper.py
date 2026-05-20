import os

from secret_key import openai_api_key
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_core.runnables import RunnableLambda

os.environ['OPENAI_API_KEY'] = openai_api_key

llm = ChatOpenAI(temperature=1)

def generate_restaurant_name_and_items(cuisine):
    prompt_template_name=PromptTemplate(
        input_variables = ['cuisine'],
        template = "I want to open a restaurant for {cuisine} food. Suggest a fancy name for this."
    )
    name_chain =  prompt_template_name | llm | StrOutputParser()

    prompt_template_items=PromptTemplate(
        input_variables = ['restaurant_name'],
        template = "Suggest exactly 10 menu items for {restaurant_name}. Return ONLY a comma-separated list. Do not number the items. Do not use bullet points."
    )

    food_items_chain = prompt_template_items | llm | StrOutputParser()

    chain = (
        RunnablePassthrough.assign(
            restaurant_name=name_chain
        )
        .assign(
            menu_items=RunnableLambda(
                lambda x: food_items_chain.invoke({
                    "restaurant_name": x['restaurant_name']
                })
            )
        )
    )

    response = chain.invoke({
        "cuisine": cuisine
    })

    return response

if __name__ == "__main__":
    print(generate_restaurant_name_and_items("Italian"))
    