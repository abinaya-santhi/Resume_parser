from pydantic import BaseModel, Field
from typing import List
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

# Define structure
class Resume(BaseModel):
    name: str = Field(description="Full name of candidate")
    email: str = Field(description="Email address")
    phone: str = Field(description="Phone number")
    skills: List[str] = Field(description="List of skills")
    education: List[str] = Field(description="Education details")
    experience: List[str] = Field(description="Work experience")
    projects: List[str] = Field(description="Projects")

# Parser
parser = PydanticOutputParser(pydantic_object=Resume)

def parse_resume(text):
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

    prompt = ChatPromptTemplate.from_template("""
    Extract structured information from the resume.

    {format_instructions}

    Resume:
    {text}
    """)

    chain = prompt | llm | parser

    result = chain.invoke({
        "text": text,
        "format_instructions": parser.get_format_instructions()
    })

    return result