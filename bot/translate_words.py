from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from globals import *
from dotenv import load_dotenv

load_dotenv()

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
response=chain.invoke({"english":"Kiss me hard before you go Summertime sadness"})
def translate_text(text,target_language):
    language = TRANSLATE_LANGUAGES.get(target_language)

    if language is None:
        raise ValueError("Noto`g`ri tarjima tilni tanlandi")

    response = chain.invoke({
        "text":text,
        "target_language":target_language,
    })

    return response.content