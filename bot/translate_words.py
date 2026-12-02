import os
from pathlib import Path
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from globals import *
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent / ".env"

print("ENV manzili:", env_path)
print("ENV fayli mavjud:", env_path.is_file())

loaded = load_dotenv(dotenv_path=env_path, override=True)

print("ENV yuklandi:", loaded)
print("API mavjud:", bool(os.getenv("GROQ_API_KEY")))
llm = ChatGroq(model_name="openai/gpt-oss-120b",temperature=0.2)

template = """
Sen professional tarjimon AI yordamchisan.Quyidagi matnning manba tilini o`zing aniqla.
Matnni {target_language} tarjima qil.

Qoidalar:
1. Matning asl manosini saqla.
2. Gramatik jihatdan to`g`ri trajima qil.
3. Matn usulubini saqla.
4. Faqat tarjima matijasini qaytar.
5. Tarjima haqida qo`shimcha izoh ber.

Tarjima qilingan mant:
{text}
"""
prompt=PromptTemplate(input_variables=["text","target_language"],template=template)
chain = prompt | llm
response = chain.invoke({
    "text": "Hello, how are you?",
    "target_language": "tatar  tiliga"
})

print(response.content)
def translate_text(text,target_language):
    language = TRANSLATE_LANGUAGES.get(target_language)

    if language is None:
        raise ValueError("Noto`g`ri tarjima tilni tanlandi")

    response = chain.invoke({
        "text":text,
        "target_language":target_language,
    })

    return response.content