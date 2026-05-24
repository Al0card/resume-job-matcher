from sklearn.metrics.pairwise import cosine_similarity

def compute_similarity(resume_embedding, job_embedding):
    similarity_score = cosine_similarity(resume_embedding.reshape(1, -1), job_embedding.reshape(1, -1))
    return float(similarity_score[0][0] * 100)