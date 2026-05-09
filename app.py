from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
from scipy.cluster.hierarchy import dendrogram, linkage
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
PLOTS_FOLDER = 'static/plots'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PLOTS_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def load_data(filename=None):
    if filename:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        df = pd.read_csv(filepath)
    else:
        # Synthetic data
        np.random.seed(42)
        n_samples = 100
        n_genes = 20
        centers = [[2,1,0.5]*7, [0,2,1.5]*7, [1,0.5,2]*6]
        X = np.random.multivariate_normal(mean=np.random.choice(centers, n_samples),
                                         cov=np.eye(n_genes)*0.1, size=(n_samples, n_genes))
        df = pd.DataFrame(X, columns=[f'Gene_{i+1}' for i in range(n_genes)])
        df['Sample_ID'] = [f'Sample_{i+1}' for i in range(n_samples)]
    return df

def preprocess_data(df):
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    data_matrix = df[numeric_cols].fillna(df[numeric_cols].mean()).values
    scaler = StandardScaler()
    data_scaled = scaler.fit_transform(data_matrix)
    return data_scaled

def perform_clustering(data_scaled, algorithm, n_clusters):
    if algorithm == "K-Means":
        model = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        labels = model.fit_predict(data_scaled)
        inertia = model.inertia_
    else:
        model = AgglomerativeClustering(n_clusters=n_clusters, linkage='ward')
        labels = model.fit_predict(data_scaled)
        inertia = None
    sil_score = silhouette_score(data_scaled, labels)
    return labels, inertia, sil_score

def generate_plots(data_scaled, labels, algorithm, n_clusters):
    plots = {}
    
    try:
        # PCA plot
        pca = PCA(n_components=2)
        pca_result = pca.fit_transform(data_scaled)
        plt.figure(figsize=(10, 6))
        scatter = plt.scatter(pca_result[:,0], pca_result[:,1], c=labels, cmap='viridis', s=50, alpha=0.6)
        plt.xlabel(f'PC1 ({pca.explained_variance_ratio_[0]:.2%})')
        plt.ylabel(f'PC2 ({pca.explained_variance_ratio_[1]:.2%})')
        plt.title('PCA Clusters')
        plt.colorbar(scatter)
        plt.grid(alpha=0.3)
        plots['pca'] = 'pca_clusters.png'
        plt.savefig(os.path.join(PLOTS_FOLDER, plots['pca']), dpi=150, bbox_inches='tight')
        plt.close()
        print("PCA plot saved")

        # Elbow plot for KMeans
        if algorithm == 'K-Means':
            wcss = []
            K_range = range(2, 11)
            for k in K_range:
                kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
                kmeans.fit(data_scaled)
                wcss.append(kmeans.inertia_)
            plt.figure(figsize=(10, 6))
            plt.plot(K_range, wcss, 'bo-', linewidth=2, markersize=8)
            plt.xlabel('Number of Clusters (k)')
            plt.ylabel('Within-Cluster Sum of Squares (WCSS)')
            plt.title('Elbow Method For Optimal k')
            plt.grid(alpha=0.3)
            plots['elbow'] = 'elbow.png'
            plt.savefig(os.path.join(PLOTS_FOLDER, plots['elbow']), dpi=150, bbox_inches='tight')
            plt.close()
            print("Elbow plot saved")

        # Heatmap
        plt.figure(figsize=(12, 6))
        sns.heatmap(data_scaled[:50], cmap='coolwarm', center=0, cbar_kws={'label': 'Scaled Expression'})
        plt.title('Gene Expression Heatmap (First 50 samples)')
        plt.ylabel('Sample')
        plt.xlabel('Gene')
        plots['heatmap'] = 'heatmap.png'
        plt.savefig(os.path.join(PLOTS_FOLDER, plots['heatmap']), dpi=150, bbox_inches='tight')
        plt.close()
        print("Heatmap saved")

        # Silhouette plot
        from sklearn.metrics import silhouette_samples
        silhouette_vals = silhouette_samples(data_scaled, labels)
        plt.figure(figsize=(10, 6))
        y_lower = 10
        for i in range(n_clusters):
            cluster_silhouette_vals = silhouette_vals[labels == i]
            cluster_silhouette_vals.sort()
            size_cluster_i = cluster_silhouette_vals.shape[0]
            y_upper = y_lower + size_cluster_i
            color = plt.cm.nipy_spectral(float(i) / n_clusters)
            plt.fill_betweenx(np.arange(y_lower, y_upper), 0, cluster_silhouette_vals, facecolor=color, edgecolor=color, alpha=0.7)
            plt.text(-0.05, y_lower + 0.5 * size_cluster_i, str(i))
            y_lower = y_upper + 10
        plt.title('Silhouette Plot')
        plt.xlabel('Silhouette coefficient values')
        plt.ylabel('Cluster label')
        plt.axvline(x=silhouette_vals.mean(), color="red", linestyle="--", label=f'Mean: {silhouette_vals.mean():.2f}')
        plt.legend()
        plt.grid(alpha=0.3)
        plots['silhouette'] = 'silhouette.png'
        plt.savefig(os.path.join(PLOTS_FOLDER, plots['silhouette']), dpi=150, bbox_inches='tight')
        plt.close()
        print("Silhouette plot saved")

        # Cluster distribution
        unique, counts = np.unique(labels, return_counts=True)
        plt.figure(figsize=(10, 6))
        bars = plt.bar(unique, counts, color=plt.cm.viridis(np.linspace(0, 1, len(unique))))
        plt.xlabel('Cluster')
        plt.ylabel('Number of Samples')
        plt.title('Cluster Distribution')
        plt.xticks(unique)
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height, f'{int(height)}', ha='center', va='bottom')
        plt.grid(axis='y', alpha=0.3)
        plots['distribution'] = 'distribution.png'
        plt.savefig(os.path.join(PLOTS_FOLDER, plots['distribution']), dpi=150, bbox_inches='tight')
        plt.close()
        print("Distribution plot saved")
        
        print("All plots generated successfully")
    except Exception as e:
        print(f"Error generating plots: {e}")
        raise

    return plots

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    try:
        print("Upload request received")
        file = request.files['file']
        print(f"File: {file}")
        if file:
            filename = file.filename
            print(f"Filename: {filename}")
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            print(f"Filepath: {filepath}")
            file.save(filepath)
            print("File saved")
            return jsonify({'success': True, 'filename': filename})
        return jsonify({'success': False, 'error': 'No file uploaded'}), 400
    except Exception as e:
        print(f"Upload error: {e}")
        return jsonify({'success': False, 'error': 'Upload failed'}), 500

@app.route('/cluster', methods=['POST'])
def cluster():
    try:
        print("=" * 50)
        print("Cluster request received")
        data = request.json
        print(f"Data: {data}")
        n_clusters = int(data.get('n_clusters', 4))
        algorithm = data.get('algorithm', 'K-Means')
        filename = data.get('filename')
        print(f"n_clusters: {n_clusters}, algorithm: {algorithm}, filename: {filename}")

        df = load_data(filename)
        print(f"Data loaded, shape: {df.shape}")
        data_scaled = preprocess_data(df)
        print("Data preprocessed")

        labels, inertia, sil_score = perform_clustering(data_scaled, algorithm, n_clusters)
        print("Clustering performed")

        plots = generate_plots(data_scaled, labels, algorithm, n_clusters)
        print("Plots generated")
        print(f"Plots: {plots}")

        response = {
            'success': True,
            'metrics': {
                'silhouette_score': round(sil_score, 3),
                'n_clusters': n_clusters,
                'inertia': round(inertia, 2) if inertia else None
            },
            'plots': plots
        }
        print(f"Sending response: {response}")
        print("=" * 50)
        return jsonify(response)
    except Exception as e:
        print(f"Cluster error: {e}")
        import traceback
        traceback.print_exc()
        print("=" * 50)
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/plots/<filename>')
def plots(filename):
    return send_from_directory(PLOTS_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=False, port=5000, use_reloader=False)
