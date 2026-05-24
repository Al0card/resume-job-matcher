from pathlib import Path
import re

# text = """
#       Nizar      Bennani      


#         AI & DATA        ENGINEER      

# /envel⌢pebennani0nizar@gmail.com        ♂phone-alt+212 762-046240        ¶ap-¶arker-altMetz, France      


#           EXPÉRIENCE      



#     Laboratoire LIPIM — ENSA Khouribga          Sept. 2025 – Mars. 2026      
# AI Researcher          Khouribga, Maroc        
#       •Implémentation, entraînement et optimisation de modèles Transformers        et mécanismes d’attention pour des tâches NLP et deep learning.      



#           PROJETS      


#     VoiceContext AI          Python     •      faster-whisper     •      Gemini API      
#       Assistant vocal Linux intégrant transcription vocale, contexte conversationnel        et génération IA via LLMs.      


# Crypto Real-Time Streaming Pipeline          Python • Kafka • PostgreSQL • Streamlit      
#         Pipeline temps réel d’analyse de prix de cryptomonnaies via architecture de streaming.      



#           COMPÉTENCES      

#     Langages :        Python,       SQL, C++,        Java      
#         AI / ML :        PyTorch,     Scikit-learn, Transformers, NLP,        Deep Learning, LLMs      


#           CERTIFICATIONS      

# IBM RAG & Agentic AI Professional Certificate        •        IBM Generative AI Engineering with LLMs      


#           LANGUES      

#       Arabe (natif)        •        Anglais (courant)        •        Français (avancé)      

# """
def clean_text(text):
    
    cleaned_text = text.lower()
    cleaned_text = re.sub(r" {2,}", " ", cleaned_text)
    cleaned_text = re.sub(r"\n{3,}", "\n\n", cleaned_text)
    cleaned_text = re.sub(r"[^\w\s@.+:/,\-–—•&()'’#]", "", cleaned_text)
    lines = cleaned_text.splitlines()
    for i in range(len(lines)):
        if lines[i]:
            lines[i] = lines[i].strip()
            
    cleaned_text = "\n".join(lines)
    cleaned_text = cleaned_text.strip()
    return cleaned_text

