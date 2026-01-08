from flask import Flask, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

@app.route('/recommend', methods=['POST'])
def recommend():
    try:
        data = request.json
        user_profile = data.get('user_profile', '')
        jobs = data.get('jobs', [])
        
        # Lấy tham số top_n (số lượng job muốn lấy), mặc định là 3
        top_n = data.get('top_n', 3)

        # Kiểm tra dữ liệu đầu vào
        if not jobs or not user_profile.strip():
            return jsonify([])

        logging.info(f"Processing User Profile: {user_profile}")
        
        # Chuẩn bị dữ liệu
        job_texts = [j['text'] for j in jobs]
        all_documents = [user_profile] + job_texts

        # Vector hóa
        tfidf_vectorizer = TfidfVectorizer(stop_words='english')
        tfidf_matrix = tfidf_vectorizer.fit_transform(all_documents)

        # Tính Cosine Similarity
        cosine_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])

        scores = cosine_sim[0]
        results = []
        for index, score in enumerate(scores):
            # Giữ ngưỡng > 0.05 để lọc bớt nhiễu
            if score > 0.05: 
                results.append({
                    "job_id": jobs[index]['id'],
                    "score": float(score)
                })

        # Sắp xếp điểm cao xuống thấp
        results = sorted(results, key=lambda x: x['score'], reverse=True)

        # --- NÂNG CẤP: CHỈ LẤY TOP N KẾT QUẢ ---
        # Cắt danh sách, lấy 'top_n' phần tử đầu tiên.
        # Nếu danh sách ít hơn top_n (ví dụ chỉ tìm được 1 job), nó sẽ trả về 1 job đó mà không lỗi.
        final_results = results[:top_n]

        logging.info(f"Returning top {len(final_results)} jobs")
        
        return jsonify(final_results)

    except Exception as e:
        logging.error(f"Error: {e}")
        return jsonify([]), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)