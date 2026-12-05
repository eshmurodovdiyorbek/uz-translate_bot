import os
from pathlib import Path

from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

from globals import TRANSLATE_LANGUAGES
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / "env"
load_dotenv(dotenv_path=ENV_PATH,override=True)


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
prompt=PromptTemplate(
    input_variables=["text","target_language"],
    template=template
)


def translate_text(text,target_language):
    language = TRANSLATE_LANGUAGES.get(target_language)

    if language is None:
        raise ValueError("Noto`g`ri tarjima tilni tanlandi")

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("AI token topilmadi.")

    llm = ChatGroq(model_name="openai/gpt-oss-120b", temperature=0.2)
    chain = prompt | llm
    response = chain.invoke({
        "text":text,
        "target_language":language,
    })

    return response.content