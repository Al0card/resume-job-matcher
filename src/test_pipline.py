from document_parser import extract_text
from preprocessing import clean_text
from pathlib import Path
from embeddings import TextEmbedder
from similarity import compute_similarity
from skills import extract_skills
def main():
    # embdder = TextEmbedder("sentence-transformers/all-MiniLM-L6-v2")
    file_path = Path("data/DATA_AI.docx")
    resume_raw = extract_text(file_path)
    resume_cleaned = clean_text(resume_raw)
    # resume_embedding = embdder.embed(resume_cleaned)
    with open("data/job_descriptions/sample_job_description.txt") as file:
        job_desc = file.read()
    job_desc_cleaned = clean_text(job_desc)
    # job_desc_embedding = embdder.embed(job_desc_cleaned)
    # sim_matrix = compute_similarity(resume_embedding, job_desc_embedding)
    # # print("resume:\n", resume_cleaned)
    # # print("job description:\n", job_desc_cleaned)
    # print("resume embedding shape: ",resume_embedding.shape)
    # print("job embedding shape: ", job_desc_embedding.shape)
    # print("match score: ", sim_matrix)
    print(extract_skills(resume_cleaned))


if __name__ == "__main__":
    main()