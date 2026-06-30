import math
from collections import Counter

# ==========================================
# 1. DATASET: Item Attributes (Content-Based)
# ==========================================
items = {
    "Course A: Python for Beginners": ["python", "programming", "beginner", "code", "fundamentals"],
    "Course B: Web Design 101": ["html", "css", "web design", "frontend", "beginner"],
    "Course C: Machine Learning Intro": ["python", "machine learning", "ai", "data", "algorithms"],
    "Course D: Advanced Web Development": ["javascript", "react", "node", "frontend", "backend", "web design"],
    "Course E: Data Science with Python": ["python", "data", "analytics", "pandas", "ai"],
    "Course F: UI/UX Masterclass": ["design", "ui", "ux", "web design", "frontend"],
    "Course G: Deep Learning & Neural Networks": ["python", "ai", "machine learning", "neural networks", "algorithms"]
}

# ==========================================
# 2. SIMILARITY LOGIC: TF-IDF & Vector Mapping
# ==========================================
def compute_tf(document):
    """
    Computes Term Frequency (TF).
    """
    tf_dict = {}
    total_words = len(document)
    word_counts = Counter(document)
    for word, count in word_counts.items():
        tf_dict[word] = count / float(total_words)
    return tf_dict

def compute_idf(documents):
    """
    Computes Inverse Document Frequency (IDF).
    """
    idf_dict = {}
    total_documents = len(documents)
    
    all_words = set([word for doc in documents for word in doc])
    
    for word in all_words:
        containing_docs = sum([1 for doc in documents if word in doc])
        idf_dict[word] = math.log10(total_documents / float(containing_docs))
    return idf_dict

def compute_tfidf(tf, idf):
    """
    Computes TF-IDF score by multiplying TF and IDF.
    """
    tfidf = {}
    for word, tf_val in tf.items():
        tfidf[word] = tf_val * idf.get(word, 0.0)
    return tfidf

def cosine_similarity(vec1, vec2):
    """
    Computes Cosine Similarity between two TF-IDF vectors.
    """
    intersection = set(vec1.keys()) & set(vec2.keys())
    numerator = sum([vec1[x] * vec2[x] for x in intersection])
    
    sum1 = sum([val**2 for val in vec1.values()])
    sum2 = sum([val**2 for val in vec2.values()])
    
    denominator = math.sqrt(sum1) * math.sqrt(sum2)
    if not denominator:
        return 0.0
    return numerator / float(denominator)

# ==========================================
# 3. ENGINE IMPLEMENTATION
# ==========================================
def main():
    print("="*60)
    print(" 🚀 DECODELABS AI RECOMMENDATION ENGINE (PROJECT 3) 🚀")
    print("="*60)
    
    all_tags = set([tag for tags in items.values() for tag in tags])
    print("Available knowledge base attributes:")
    print(f"[{', '.join(sorted(list(all_tags)))}]")
    print("-" * 60)
    
    print("\nTell us what you want to learn.")
    user_input = input("Enter your interests (comma-separated): ").lower()
    
    user_profile = [tag.strip() for tag in user_input.split(',') if tag.strip()]
    
    if not user_profile:
        print("\n[SYSTEM] No input provided. System exiting.")
        return
        
    print("\n[SYSTEM] Analyzing user profile and mapping vectors...")
    
    documents = list(items.values())
    idf_dict = compute_idf(documents)
    
    item_tfidfs = {}
    for item_name, tags in items.items():
        tf = compute_tf(tags)
        item_tfidfs[item_name] = compute_tfidf(tf, idf_dict)
        
    user_tf = compute_tf(user_profile)
    user_tfidf = compute_tfidf(user_tf, idf_dict)
    
    print("[SYSTEM] Calculating TF-IDF weighting and similarity scores...")
    similarities = {}
    for item_name, item_tfidf in item_tfidfs.items():
        sim_score = cosine_similarity(user_tfidf, item_tfidf)
        if sim_score > 0:
            similarities[item_name] = sim_score
        
    sorted_items = sorted(similarities.items(), key=lambda x: x[1], reverse=True)
    top_recommendations = sorted_items[:3]
    
    print("\n" + "="*60)
    print(" 🎯 TOP RECOMMENDATIONS FOR YOU 🎯")
    print("="*60)
    
    if not top_recommendations:
        print("No strong recommendations found for your specific interests.")
        print("Our recommendation logic works best with the listed tags!")
    else:
        for item_name, score in top_recommendations:
            percentage = score * 100
            print(f"✅ {item_name}")
            print(f"   Similarity Match: {percentage:.1f}%")
            print(f"   Matched Attributes: {', '.join(items[item_name])}")
            print("-" * 60)
        
if __name__ == "__main__":
    main()
