# 🧬 Gene Expression Clustering Dashboard

## Overview
Advanced Machine Learning Dashboard for clustering gene expression data. Features multiple clustering algorithms, interactive visualizations, and comprehensive biological data analysis. Minimizes intra-cluster distances for biologically meaningful clusters.

**Tech Stack:**
- **UI Framework:** Streamlit
- **ML Libraries:** scikit-learn, scipy
- **Visualization:** Plotly, matplotlib, seaborn
- **Data Processing:** pandas, numpy

## ✨ Features

### 🔬 Advanced Clustering
- **K-Means Clustering** - Minimizes intra-cluster distances
- **Hierarchical Clustering** - Ward linkage method
- **Automatic Parameter Optimization** - Elbow method for optimal k

### 📊 Interactive Visualizations
- **PCA 2D Visualization** - Color-coded clusters with explained variance
- **Gene Expression Heatmap** - Clustered expression patterns
- **Hierarchical Dendrogram** - Tree-based cluster relationships
- **Silhouette Analysis** - Cluster quality assessment
- **Cluster Distribution** - Bar chart of cluster sizes

### 🎯 Quality Metrics
- **Silhouette Score** - Measures cluster separation quality
- **Within-Cluster Sum of Squares (WCSS)** - Intra-cluster distance metric
- **Explained Variance** - PCA component analysis

### 🎨 Modern UI/UX
- **Responsive Dashboard Layout** - Professional data science interface
- **Interactive Controls** - Sidebar configuration panel
- **Real-time Updates** - Dynamic visualization generation
- **Download Results** - Export cluster assignments as CSV

## 🚀 Quick Start

### 1. Setup Environment
```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Dashboard
```bash
# Using batch file (recommended)
double-click run_streamlit.bat

# Or directly
streamlit run app.py
```

### 3. Access Dashboard
Open http://localhost:8501 in your browser

## 📋 Usage Guide

### Data Input
1. **Upload CSV File** - Gene expression matrix (samples × genes)
2. **Or Use Synthetic Data** - Auto-generated biologically realistic data

### Configuration
- **Algorithm Selection:** Choose between K-Means or Hierarchical Clustering
- **Number of Clusters:** Slider control (2-10 clusters)
- **Run Analysis:** Click to perform clustering and generate visualizations

### Results Interpretation
- **Metrics Cards:** Key performance indicators at the top
- **PCA Plot:** 2D visualization of cluster separation
- **Heatmap:** Gene expression patterns across clusters
- **Silhouette Plot:** Individual sample cluster quality
- **Cluster Distribution:** Size of each identified cluster

## 📊 Sample Data Format

### CSV Structure
```
Gene1,Gene2,Gene3,...,GeneN
2.1,0.8,1.2,...,3.4
1.5,2.3,0.9,...,1.8
...
```

- **Rows:** Individual samples/cells
- **Columns:** Gene expression values
- **Format:** CSV with numeric values

## 🧪 Technical Details

### Clustering Algorithms

#### K-Means
- **Objective:** Minimize within-cluster sum of squares
- **Initialization:** K-means++ for better convergence
- **Optimization:** Multiple random starts (n_init=10)

#### Hierarchical Clustering
- **Linkage:** Ward's minimum variance method
- **Distance:** Euclidean distance matrix
- **Visualization:** Dendrogram with optimal cut

### Quality Metrics

#### Silhouette Score
- **Range:** -1 to +1 (higher = better clusters)
- **Interpretation:** >0.5 excellent, 0.25-0.5 good, <0.25 poor

#### Elbow Method
- **WCSS:** Within-cluster sum of squares
- **Optimal k:** Point of maximum curvature reduction

### Preprocessing
- **Normalization:** StandardScaler (zero mean, unit variance)
- **Missing Values:** Mean imputation
- **Dimensionality:** PCA reduction for visualization

## 🎯 Use Cases

- **Bioinformatics Research** - Gene expression analysis
- **Medical Research** - Patient stratification
- **Drug Discovery** - Target identification
- **Academic Projects** - ML demonstrations
- **Data Science Portfolio** - Professional showcase

## 📈 Performance

- **Data Size:** Handles 1000+ samples × 50+ genes
- **Real-time Processing:** Interactive parameter tuning
- **Memory Efficient:** Optimized for large datasets
- **Visualization Speed:** Fast rendering with Plotly

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Add clustering algorithms or visualizations
4. Test with synthetic and real data
5. Submit pull request

## 📄 License

MIT License - Free for academic and commercial use

---

**Built with ❤️ for the bioinformatics and data science community**
Sample2,1.9,1.1,...,0.9
...
```

## Optimization Explanation
**K-Means Objective:** Minimize `inertia = Σ_{c∈clusters} Σ_{i∈c} ||x_i - μ_c||²`
- Lower inertia → tighter clusters
- Silhouette score validates cluster quality (-1 to 1)

## Directory Structure
```
├── app.py                 # Streamlit dashboard (main app)
├── requirements.txt       # Dependencies
├── templates/
│   └── index.html         # Main UI
├── static/
│   ├── style.css          # Modern responsive styles
│   ├── script.js          # AJAX interactivity
│   ├── plots/             # Generated plots (auto-created)
│   └── uploads/           # Uploaded CSVs (auto-created)
├── TODO.md               # Progress tracker
└── README.md             # This file
```

## Testing
1. Run app, use synthetic data → Should show 4 clusters (from make_blobs)
2. Create sample CSV, upload → Verify clustering works
3. Check console for errors

## Troubleshooting
- **No plots:** Ensure `static/plots/` writable
- **Import errors:** `pip install -r requirements.txt`
- **Large files:** Max 16MB limit

**Academic-ready demo for AI/ML projects! 🎓**
