# TOP 50 AI/ML INTERVIEW QUESTIONS - ANSWERS

## I. GENERAL AI & ML CONCEPTS

### Q1: What is the difference between AI, Machine Learning, and Deep Learning?
**Answer:**
- **Artificial Intelligence (AI):** The broad concept of machines being able to carry out tasks in a way that we would consider "smart." It encompasses everything from rule-based systems to neural networks.
- **Machine Learning (ML):** A subset of AI where machines learn from data without being explicitly programmed. Instead of hard-coded rules, algorithms identify patterns and make decisions.
- **Deep Learning (DL):** A subset of ML that uses neural networks with multiple layers (deep neural networks). It excels at processing unstructured data like images, audio, and text.

**Analogy:** AI is the universe, ML is a galaxy within it, and DL is a star within that galaxy.

---

### Q2: What are the main types of Machine Learning?
**Answer:**
1. **Supervised Learning:** Learns from labeled data (input-output pairs). Examples: classification, regression.
2. **Unsupervised Learning:** Finds patterns in unlabeled data. Examples: clustering, dimensionality reduction.
3. **Semi-supervised Learning:** Uses a mix of labeled and unlabeled data.
4. **Reinforcement Learning:** Learns by interacting with an environment and receiving rewards/penalties.
5. **Self-supervised Learning:** Generates labels from the data itself (e.g., BERT masked language modeling).

---

### Q3: Explain the difference between supervised and unsupervised learning.
**Answer:**
- **Supervised Learning:** The algorithm is trained on a labeled dataset where both input features and correct output labels are provided. Goal: learn a mapping function from input to output. Examples: spam detection (classification), house price prediction (regression).
- **Unsupervised Learning:** The algorithm works with unlabeled data and tries to find hidden patterns or intrinsic structures. No correct answers are provided. Examples: customer segmentation (clustering), anomaly detection, PCA (dimensionality reduction).

---

### Q4: What is overfitting and underfitting?
**Answer:**
- **Overfitting:** The model learns the training data too well, including noise and outliers. It performs excellently on training data but poorly on unseen data (high variance, low bias). Causes: too complex model, too few training examples, training too long.
- **Underfitting:** The model is too simple to capture the underlying pattern in the data. It performs poorly on both training and test data (high bias, low variance). Causes: model too simple, insufficient features, too much regularization.

**Solution for overfitting:** More data, regularization (L1/L2), dropout, early stopping, cross-validation, simpler model.
**Solution for underfitting:** More features, more complex model, less regularization, longer training.

---

### Q5: How do you evaluate a machine learning model?
**Answer:**
- **Classification:** Accuracy, Precision, Recall, F1-Score, ROC-AUC, Confusion Matrix
- **Regression:** MSE, RMSE, MAE, R² Score, Adjusted R²
- **Clustering:** Silhouette Score, Davies-Bouldin Index, Elbow Method
- **General:** Cross-validation, Learning Curves, Train/Test split evaluation

The choice depends on the problem type and business requirements. For imbalanced datasets, F1-score and AUC-ROC are preferred over accuracy.

---

### Q6: What is the bias-variance trade-off?
**Answer:**
- **Bias:** Error from overly simplistic assumptions in the learning algorithm. High bias causes underfitting.
- **Variance:** Error from sensitivity to small fluctuations in the training set. High variance causes overfitting.
- **Trade-off:** Increasing model complexity reduces bias but increases variance. Decreasing complexity increases bias but reduces variance. The goal is to find the sweet spot that minimizes total error (bias² + variance + irreducible error).

---

### Q7: Explain cross-validation and why it's important.
**Answer:**
Cross-validation is a technique to assess how well a model generalizes to an independent dataset.

**K-Fold Cross-Validation:**
1. Split data into K equal folds
2. Train on K-1 folds, validate on the remaining fold
3. Repeat K times, each time with a different validation fold
4. Average the K performance scores

**Why important:**
- Provides more reliable performance estimate than a single train/test split
- Reduces the chance of overfitting to a particular train/test split
- Makes better use of limited data
- Helps in hyperparameter tuning

**Variants:** Stratified K-Fold (preserves class distribution), Leave-One-Out (K=N), Time Series Split.

---

### Q8: What are precision, recall, F1-score, and accuracy?
**Answer:**
Given a binary classification with Positive/Negative classes:

- **Accuracy** = (TP + TN) / (TP + TN + FP + FN) — Overall correctness
- **Precision** = TP / (TP + FP) — Of all predicted positives, how many are actually positive? (Quality)
- **Recall (Sensitivity)** = TP / (TP + FN) — Of all actual positives, how many did we find? (Coverage)
- **F1-Score** = 2 × (Precision × Recall) / (Precision + Recall) — Harmonic mean of precision and recall

**When to use which:**
- **Precision** matters when FP is costly (e.g., spam classification — don't want to mark legitimate emails as spam)
- **Recall** matters when FN is costly (e.g., cancer detection — don't want to miss actual cancer cases)
- **F1** when you need a balance between precision and recall

---

### Q9: What is the difference between classification and regression?
**Answer:**
- **Classification:** Predicts a discrete class label (categorical output). Examples: spam/not-spam, cat/dog/bird, fraud detection. Algorithms: Logistic Regression, Decision Trees, SVM, Random Forest, Neural Networks.
- **Regression:** Predicts a continuous numerical value. Examples: house price, stock price, temperature. Algorithms: Linear Regression, Polynomial Regression, SVR, Neural Networks.

**Key difference:** Classification outputs categories; regression outputs numbers.

---

### Q10: What are some real-world applications of AI/ML?
**Answer:**
- **Healthcare:** Disease diagnosis, drug discovery, medical imaging analysis
- **Finance:** Fraud detection, algorithmic trading, credit scoring
- **Retail:** Recommendation systems, demand forecasting, inventory management
- **Transportation:** Autonomous vehicles, route optimization, traffic prediction
- **Security:** Facial recognition, intrusion detection, malware classification
- **NLP:** Chatbots, translation, sentiment analysis, text summarization
- **Manufacturing:** Predictive maintenance, quality control, supply chain optimization

---

## II. DATA PREPROCESSING & FEATURE ENGINEERING

### Q11: How do you handle missing data in a dataset?
**Answer:**
1. **Remove rows/columns:** If missing data is minimal (<5%) or a column has too many missing values
2. **Mean/Median/Mode imputation:** Replace missing values with central tendency measure
3. **Forward/Backward fill:** For time series data
4. **Interpolation:** Linear, polynomial, or spline interpolation
5. **KNN imputation:** Use nearest neighbors to estimate missing values
6. **Model-based imputation:** Train a model to predict missing values
7. **Indicator variable:** Add a binary column indicating whether value was missing
8. **Multiple imputation:** Create multiple datasets with different imputations and combine results

**Choice depends on:** Amount of missing data, data type, missing mechanism (MCAR, MAR, MNAR).

---

### Q12: What is normalization and standardization?
**Answer:**
- **Normalization (Min-Max Scaling):** Rescales features to range [0, 1]
  - Formula: X_norm = (X - X_min) / (X_max - X_min)
  - Use when: Data doesn't follow normal distribution, algorithms need bounded input (neural networks, KNN)
  
- **Standardization (Z-score):** Rescales to mean=0, std=1
  - Formula: X_std = (X - μ) / σ
  - Use when: Data follows normal distribution, algorithms assume centered data (SVM, logistic regression, PCA)

**Key difference:** Normalization is affected by outliers; standardization is more robust to outliers.

---

### Q13: What is one-hot encoding? When would you use it?
**Answer:**
One-hot encoding converts categorical variables into binary vectors. Each category becomes a binary column.

**Example:** Color = {Red, Green, Blue} → Red=[1,0,0], Green=[0,1,0], Blue=[0,0,1]

**When to use:**
- Nominal categorical variables (no inherent order)
- When using algorithms that can't handle categorical data directly (linear regression, neural networks)

**When NOT to use:**
- High cardinality features (too many unique values) — creates too many columns
- Tree-based models can handle categorical variables directly
- Use label encoding or target encoding instead for ordinal data

---

### Q14: How do you handle categorical variables?
**Answer:**
1. **Label Encoding:** Assign integer labels (0, 1, 2...) — for ordinal data
2. **One-Hot Encoding:** Binary columns for each category — for nominal data
3. **Target Encoding:** Replace category with mean of target variable
4. **Frequency Encoding:** Replace category with its frequency
5. **Binary Encoding:** Convert categories to binary code
6. **Hashing:** Hash categories into fixed number of columns
7. **Embedding:** Learn dense vector representations (deep learning)

---

### Q15: What is feature selection and why is it important?
**Answer:**
Feature selection is the process of selecting the most relevant features for model training.

**Why important:**
- Reduces overfitting by removing noise
- Improves model performance and accuracy
- Reduces training time
- Improves model interpretability
- Reduces dimensionality

**Methods:**
- **Filter methods:** Correlation, Chi-square, Mutual Information, Variance Threshold
- **Wrapper methods:** Forward selection, Backward elimination, Recursive Feature Elimination (RFE)
- **Embedded methods:** L1 regularization (Lasso), Feature importance from tree models

---

### Q16: What is dimensionality reduction? Explain PCA.
**Answer:**
Dimensionality reduction reduces the number of features while preserving important information.

**PCA (Principal Component Analysis):**
1. Standardize the data
2. Compute covariance matrix
3. Calculate eigenvectors and eigenvalues
4. Select top K eigenvectors (principal components) by eigenvalue magnitude
5. Project data onto the new K-dimensional space

**Properties:**
- Unsupervised linear technique
- Maximizes variance in the data
- Components are orthogonal (uncorrelated)
- First component captures the most variance

**Other methods:** t-SNE, UMAP, LDA, Autoencoders, Factor Analysis

---

### Q17: What is the curse of dimensionality?
**Answer:**
As the number of features (dimensions) increases, the data becomes increasingly sparse, making it difficult for algorithms to find meaningful patterns.

**Problems:**
- Distance metrics become less meaningful (all points become equidistant)
- Data sparsity increases exponentially
- Model complexity and training time increase
- Overfitting risk increases
- Visualization becomes impossible beyond 3D

**Solutions:** Feature selection, dimensionality reduction (PCA, t-SNE), regularization, more data collection.

---

### Q18: What is feature scaling and when should it be applied?
**Answer:**
Feature scaling transforms features to a similar scale.

**Methods:** Normalization (Min-Max), Standardization (Z-score), Robust Scaling (using median/IQR)

**When required:**
- Distance-based algorithms: KNN, K-Means, SVM
- Gradient descent-based: Neural Networks, Linear/Logistic Regression
- PCA (sensitive to feature scales)

**When NOT required:**
- Tree-based models (Decision Trees, Random Forest, XGBoost) — they are scale-invariant
- Naive Bayes

---

### Q19: How do you deal with imbalanced datasets?
**Answer:**
**Data-level approaches:**
- Oversampling minority class (SMOTE, ADASYN, random oversampling)
- Undersampling majority class (random, Tomek links, NearMiss)
- Combination (SMOTE + Tomek)

**Algorithm-level approaches:**
- Class weights (most algorithms support `class_weight='balanced'`)
- Threshold tuning (adjust decision threshold)
- Cost-sensitive learning

**Evaluation:**
- Use F1-score, Precision-Recall AUC instead of accuracy
- Use stratified cross-validation

**Ensemble methods:** BalancedRandomForest, EasyEnsemble, RUSBoost

---

### Q20: Explain the role of EDA (Exploratory Data Analysis) in ML.
**Answer:**
EDA is the critical first step in any ML project to understand the data before modeling.

**Key activities:**
- **Summary statistics:** Mean, median, std, quartiles, skewness, kurtosis
- **Distribution analysis:** Histograms, box plots, KDE plots
- **Correlation analysis:** Heatmaps, scatter plots, pair plots
- **Missing data analysis:** Identify patterns of missingness
- **Outlier detection:** Box plots, Z-score, IQR method
- **Feature relationships:** Identify multicollinearity, interactions
- **Target analysis:** Class distribution, relationship with features

**Tools:** Pandas profiling, Matplotlib, Seaborn, Plotly

---

## III. MACHINE LEARNING ALGORITHMS

### Q21: How does the Decision Tree algorithm work?
**Answer:**
A Decision Tree recursively splits data based on feature values to create homogeneous subsets.

**Process:**
1. Select the best feature to split on (using Gini Impurity or Information Gain/Entropy)
2. Split the data based on the selected feature
3. Repeat recursively for each subset
4. Stop when: max depth reached, min samples per leaf, pure node, or no improvement

**Splitting criteria:**
- **Gini Impurity:** Measures probability of misclassification. Gini = 1 - Σ(p_i²)
- **Information Gain:** Reduction in entropy. Entropy = -Σ(p_i × log₂(p_i))

**Pros:** Interpretable, handles non-linear data, no scaling needed
**Cons:** Prone to overfitting, unstable (small data changes → different tree), biased toward high-cardinality features

---

### Q22: What is the difference between bagging and boosting?
**Answer:**
**Bagging (Bootstrap Aggregating):**
- Trains multiple models in parallel on random subsets of data
- Each model votes/averages for final prediction
- Reduces variance (prevents overfitting)
- Example: Random Forest
- Models are independent

**Boosting:**
- Trains models sequentially, each correcting errors of the previous
- Misclassified samples get higher weights in next iteration
- Reduces bias (improves accuracy)
- Examples: AdaBoost, Gradient Boosting, XGBoost, LightGBM
- Models are dependent

---

### Q23: Explain how the K-Nearest Neighbors algorithm works.
**Answer:**
KNN is a lazy learning algorithm that classifies based on the majority vote of K nearest neighbors.

**Process:**
1. Choose K (number of neighbors)
2. Calculate distance between query point and all training points (Euclidean, Manhattan, Minkowski)
3. Select K nearest points
4. For classification: majority vote; for regression: average

**Key considerations:**
- K selection: odd K for binary classification, use cross-validation
- Feature scaling is critical (distance-based)
- Curse of dimensionality affects performance
- Time complexity: O(n) for prediction (slow for large datasets)

---

### Q24: What is the intuition behind Support Vector Machines?
**Answer:**
SVM finds the optimal hyperplane that maximizes the margin between classes.

**Key concepts:**
- **Support Vectors:** Data points closest to the decision boundary
- **Margin:** Distance between hyperplane and nearest data points
- **Kernel Trick:** Maps data to higher dimensions for non-linear separation
- **Soft Margin:** Allows some misclassification (C parameter) for better generalization

**Common kernels:** Linear, Polynomial, RBF (Gaussian), Sigmoid

**Pros:** Effective in high dimensions, memory efficient (uses support vectors only), versatile with kernels
**Cons:** Slow for large datasets, sensitive to feature scaling, doesn't provide probability estimates directly

---

### Q25: How does Naive Bayes classifier work?
**Answer:**
Based on Bayes' Theorem with the "naive" assumption of feature independence.

**Formula:** P(y|X) = P(X|y) × P(y) / P(X)

**Process:**
1. Calculate prior probability P(y) for each class
2. Calculate likelihood P(X|y) for each feature given each class
3. Multiply likelihoods (naive independence assumption)
4. Select class with highest posterior probability

**Variants:**
- **Gaussian NB:** For continuous features (assumes normal distribution)
- **Multinomial NB:** For discrete counts (text classification)
- **Bernoulli NB:** For binary features

**Pros:** Fast, works well with high dimensions, good for text classification
**Cons:** Independence assumption rarely holds, zero probability problem (use Laplace smoothing)

---

### Q26: What is the difference between Random Forest and XGBoost?
**Answer:**
| Aspect | Random Forest | XGBoost |
|--------|--------------|---------|
| Type | Bagging (parallel) | Boosting (sequential) |
| Trees | Deep, independent | Shallow, sequential |
| Goal | Reduce variance | Reduce bias |
| Speed | Faster training | Slower but often more accurate |
| Overfitting | Less prone | More prone (needs tuning) |
| Default performance | Good out-of-box | Needs tuning for best results |
| Regularization | Implicit (randomness) | Explicit (L1/L2, max_depth) |

---

### Q27: How do gradient descent and stochastic gradient descent differ?
**Answer:**
**Gradient Descent (Batch):**
- Uses entire dataset to compute gradient
- Stable convergence but slow for large datasets
- Memory intensive

**Stochastic Gradient Descent (SGD):**
- Uses one random sample per iteration
- Fast but noisy convergence
- Can escape local minima due to noise

**Mini-batch Gradient Descent:**
- Compromise: uses small batches (32-512 samples)
- Most commonly used in practice
- Benefits from vectorized operations

**Variants:** Momentum, RMSprop, Adam (adaptive learning rate)

---

### Q28: Explain logistic regression and where it's used.
**Answer:**
Despite its name, logistic regression is a classification algorithm.

**How it works:**
1. Computes weighted sum of inputs: z = w·x + b
2. Applies sigmoid function: σ(z) = 1/(1+e^(-z))
3. Output is probability between 0 and 1
4. Threshold at 0.5 for binary classification

**Loss function:** Binary Cross-Entropy (Log Loss)

**Use cases:** Spam detection, credit scoring, disease prediction, customer churn

**Pros:** Interpretable (feature weights), probabilistic output, efficient
**Cons:** Assumes linear decision boundary, sensitive to outliers

---

### Q29: What are ensemble models?
**Answer:**
Ensemble models combine multiple base models to improve performance.

**Types:**
1. **Bagging:** Parallel training on random subsets (Random Forest)
2. **Boosting:** Sequential training, correcting errors (XGBoost, AdaBoost)
3. **Stacking:** Multiple models feed into a meta-learner
4. **Blending:** Similar to stacking but uses holdout set
5. **Voting:** Majority vote (hard) or average probability (soft)

**Why they work:** Different models capture different patterns; combining reduces both bias and variance.

---

### Q30: What is the difference between L1 and L2 regularization?
**Answer:**
**L1 Regularization (Lasso):**
- Adds penalty: λ × Σ|w_i|
- Can drive weights to exactly zero (feature selection)
- Produces sparse models
- Good for feature selection

**L2 Regularization (Ridge):**
- Adds penalty: λ × Σ(w_i²)
- Shrinks weights toward zero but not exactly zero
- Produces dense models
- Good for handling multicollinearity

**Elastic Net:** Combines L1 and L2: λ₁×Σ|w_i| + λ₂×Σ(w_i²)

---

## IV. DEEP LEARNING & NEURAL NETWORKS

### Q31: What is a perceptron?
**Answer:**
A perceptron is the simplest neural network — a single artificial neuron.

**Structure:**
1. Inputs (x₁, x₂, ..., xₙ) with weights (w₁, w₂, ..., wₙ)
2. Weighted sum: z = Σ(wᵢ × xᵢ) + b
3. Activation function: output = step(z)

**Limitation:** Can only learn linear decision boundaries. Cannot solve XOR problem.

**Solution:** Multi-Layer Perceptron (MLP) with hidden layers and non-linear activations.

---

### Q32: How do activation functions like ReLU, Sigmoid, and Tanh work?
**Answer:**
**Sigmoid:** σ(x) = 1/(1+e^(-x))
- Output: (0, 1)
- Use: Output layer for binary classification
- Problem: Vanishing gradient, not zero-centered

**Tanh:** tanh(x) = (e^x - e^(-x))/(e^x + e^(-x))
- Output: (-1, 1)
- Zero-centered (better than sigmoid)
- Problem: Vanishing gradient

**ReLU:** f(x) = max(0, x)
- Output: [0, ∞)
- Most popular for hidden layers
- Fast computation, no vanishing gradient for positive values
- Problem: Dying ReLU (neurons can get stuck at 0)

**Variants:** Leaky ReLU, ELU, GELU, Swish, Mish

---

### Q33: What are epochs, batch size, and learning rate?
**Answer:**
- **Epoch:** One complete pass through the entire training dataset
- **Batch Size:** Number of samples processed before the model updates its weights
- **Learning Rate:** Step size for weight updates during gradient descent

**Relationships:**
- More epochs → better learning (but risk overfitting)
- Larger batch → faster training, more memory, potentially worse generalization
- Higher learning rate → faster convergence but may overshoot minimum
- Lower learning rate → slower but more precise convergence

---

### Q34: What is the vanishing gradient problem?
**Answer:**
During backpropagation, gradients are multiplied through chain rule. When using activation functions like sigmoid/tanh (with gradients < 1), repeated multiplication causes gradients to become extremely small.

**Effects:**
- Early layers learn very slowly or not at all
- Network fails to learn long-range dependencies

**Solutions:**
- ReLU activation (gradient = 1 for positive values)
- Residual connections (ResNet)
- LSTM/GRU for sequence models
- Batch normalization
- Proper weight initialization (Xavier, He)

---

### Q35: What is the difference between CNN and RNN?
**Answer:**
**CNN (Convolutional Neural Network):**
- Designed for spatial data (images, video)
- Uses convolution filters to detect local patterns
- Translation invariant
- Architecture: Conv → Pool → FC layers

**RNN (Recurrent Neural Network):**
- Designed for sequential data (text, time series)
- Has memory (hidden state) to capture temporal dependencies
- Processes sequences step by step
- Variants: LSTM, GRU (solve vanishing gradient)

**When to use:**
- CNN: Image classification, object detection, image segmentation
- RNN/LSTM: Text generation, machine translation, speech recognition, time series

---

### Q36: How does an LSTM work and where is it used?
**Answer:**
LSTM (Long Short-Term Memory) is an RNN variant that solves the vanishing gradient problem using gates.

**Three gates:**
1. **Forget Gate:** Decides what information to discard from cell state
2. **Input Gate:** Decides what new information to store
3. **Output Gate:** Decides what to output based on cell state

**Cell state:** Acts as a "conveyor belt" for information flow

**Use cases:** Text generation, machine translation, speech recognition, time series prediction, music generation

---

### Q37: What are convolutional layers in CNN?
**Answer:**
Convolutional layers apply learnable filters (kernels) to input data to extract features.

**Process:**
1. Slide filter over input (element-wise multiplication + sum)
2. Produces feature map (activation map)
3. Multiple filters learn different features (edges, textures, patterns)

**Key parameters:**
- **Filter size:** 3×3, 5×5, 7×7
- **Stride:** Step size for sliding (1, 2)
- **Padding:** Add zeros to border (valid/same)
- **Number of filters:** Determines output depth

**Properties:** Parameter sharing, local connectivity, translation invariance

---

### Q38: What is transfer learning?
**Answer:**
Transfer learning uses a pre-trained model (trained on large dataset like ImageNet) as a starting point for a new task.

**Approaches:**
1. **Feature Extraction:** Freeze pre-trained layers, only train new classifier
2. **Fine-tuning:** Unfreeze some/all layers and train with small learning rate

**Benefits:**
- Requires less training data
- Faster training
- Better performance (especially with limited data)

**Common pre-trained models:** ResNet, VGG, EfficientNet (vision); BERT, GPT (NLP)

---

### Q39: What is dropout and why is it used?
**Answer:**
Dropout is a regularization technique that randomly "drops" (sets to 0) a fraction of neurons during training.

**How it works:**
- During training: Each neuron is kept with probability p (e.g., 0.5)
- During inference: All neurons active, weights scaled by p

**Why it works:**
- Prevents co-adaptation of neurons
- Acts as ensemble of many sub-networks
- Reduces overfitting

**Typical values:** 0.2-0.5 for hidden layers, 0.5 for input layers

---

### Q40: How do you prevent overfitting in deep learning models?
**Answer:**
1. **More data** or data augmentation
2. **Regularization:** L1/L2 weight penalty
3. **Dropout:** Random neuron deactivation
4. **Early stopping:** Stop training when validation loss increases
5. **Batch normalization:** Normalizes layer inputs
6. **Reduce model complexity:** Fewer layers/parameters
7. **Data augmentation:** Transform training data (flip, rotate, crop)
8. **Cross-validation:** Better evaluation
9. **Transfer learning:** Use pre-trained models
10. **Learning rate scheduling:** Reduce LR over time

---

## V. NATURAL LANGUAGE PROCESSING

### Q41: What is tokenization in NLP?
**Answer:**
Tokenization splits text into smaller units (tokens) — words, subwords, or characters.

**Types:**
- **Word tokenization:** "I love AI" → ["I", "love", "AI"]
- **Subword tokenization:** "unhappiness" → ["un", "happiness"] (BPE, WordPiece)
- **Character tokenization:** "AI" → ["A", "I"]
- **Sentence tokenization:** Split text into sentences

**Tools:** NLTK, spaCy, Hugging Face Tokenizers, SentencePiece

---

### Q42: How do word embeddings like Word2Vec or GloVe work?
**Answer:**
Word embeddings represent words as dense vectors where similar words have similar vectors.

**Word2Vec:**
- **CBOW:** Predicts target word from context words
- **Skip-gram:** Predicts context words from target word
- Trains a shallow neural network; the weight matrix becomes embeddings

**GloVe (Global Vectors):**
- Based on word co-occurrence matrix
- Factorizes the co-occurrence matrix to get word vectors
- Combines global statistics with local context

**Properties:** king - man + woman ≈ queen (analogical reasoning)

**Modern alternatives:** FastText, ELMo, BERT embeddings

---

### Q43: What is the difference between stemming and lemmatization?
**Answer:**
**Stemming:** Crudely chops off word suffixes using rules.
- "running" → "run", "better" → "better", "studies" → "studi"
- Fast but may produce non-words
- Algorithms: Porter, Snowball, Lancaster

**Lemmatization:** Uses vocabulary and morphological analysis to return the base form (lemma).
- "running" → "run", "better" → "good", "studies" → "study"
- Slower but produces valid words
- Requires POS tagging for best results

**Use stemming** when speed matters; **lemmatization** when accuracy matters.

---

### Q44: What is TF-IDF and why is it used?
**Answer:**
TF-IDF (Term Frequency-Inverse Document Frequency) measures word importance in a document relative to a corpus.

**Formula:**
- TF(t,d) = count of t in d / total words in d
- IDF(t) = log(N / df(t)) where N = total documents, df = documents containing t
- TF-IDF(t,d) = TF(t,d) × IDF(t)

**Intuition:**
- High TF: word appears frequently in this document
- High IDF: word is rare across corpus (more discriminative)
- High TF-IDF: word is important to this document

**Use cases:** Information retrieval, text classification, keyword extraction, document similarity

---

### Q45: What are Transformers in NLP?
**Answer:**
Transformers are a neural network architecture based entirely on attention mechanisms (no recurrence or convolution).

**Key components:**
- **Self-Attention:** Each token attends to all other tokens
- **Multi-Head Attention:** Multiple attention patterns in parallel
- **Positional Encoding:** Injects position information
- **Feed-Forward Networks:** Applied to each position independently
- **Layer Normalization & Residual Connections**

**Advantages over RNNs:**
- Parallel processing (much faster training)
- Better at capturing long-range dependencies
- Scalable to very large models

**Examples:** BERT, GPT, T5, LLaMA, PaLM

---

## VI. MODEL DEPLOYMENT & MLOps

### Q46: How do you save and load a trained model in Python?
**Answer:**
**Keras/TensorFlow:**
```python
model.save('model.keras')           # Save
model = keras.load_model('model.keras')  # Load
```

**Pickle (scikit-learn):**
```python
import pickle
pickle.dump(model, open('model.pkl', 'wb'))  # Save
model = pickle.load(open('model.pkl', 'rb'))  # Load
```

**Joblib (scikit-learn, better for large models):**
```python
import joblib
joblib.dump(model, 'model.joblib')   # Save
model = joblib.load('model.joblib')   # Load
```

**ONNX:** Cross-platform model format for deployment

---

### Q47: What is model drift and how do you monitor it?
**Answer:**
Model drift is the degradation of model performance over time due to changes in data distribution.

**Types:**
- **Data drift:** Input data distribution changes
- **Concept drift:** Relationship between input and output changes

**Monitoring:**
- Track prediction distributions over time
- Compare feature statistics (mean, std) between training and production
- Monitor model performance metrics on labeled data
- Use statistical tests (KS test, PSI) to detect distribution changes
- Set up alerts for significant drift

**Mitigation:** Regular retraining, online learning, feature store, data validation

---

### Q48: How do you deploy a machine learning model as an API?
**Answer:**
**Common approaches:**

1. **Flask/FastAPI:**
```python
from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    prediction = model.predict(data['features'])
    return jsonify({'prediction': prediction.tolist()})
```

2. **TensorFlow Serving:** High-performance serving for TF models
3. **TorchServe:** For PyTorch models
4. **Seldon Core / KServe:** Kubernetes-native model serving
5. **Cloud services:** AWS SageMaker, GCP Vertex AI, Azure ML

**Best practices:** Input validation, versioning, monitoring, A/B testing, containerization

---

### Q49: What are common tools for deploying ML models?
**Answer:**
- **API Frameworks:** Flask, FastAPI, Django
- **Serving:** TensorFlow Serving, TorchServe, Triton Inference Server
- **Containerization:** Docker, Kubernetes
- **Orchestration:** Kubeflow, MLflow, Seldon Core
- **Cloud Platforms:** AWS SageMaker, GCP Vertex AI, Azure ML
- **Monitoring:** Prometheus, Grafana, Evidently AI
- **Experiment Tracking:** MLflow, Weights & Biases, Neptune
- **Feature Store:** Feast, Tecton

---

### Q50: Explain the CI/CD pipeline in MLOps.
**Answer:**
CI/CD in MLOps automates the process of building, testing, and deploying ML models.

**Continuous Integration (CI):**
- Code linting and style checks
- Unit tests for data processing and model code
- Data validation tests
- Model training on sample data
- Model performance benchmarks

**Continuous Delivery (CD):**
- Model packaging (Docker container)
- Model registry update
- Staged deployment (staging → production)
- A/B testing or canary deployment
- Automated rollback on failure

**Continuous Training (CT):**
- Automated retraining on new data
- Data drift detection triggers retraining
- Model performance monitoring

**Tools:** GitHub Actions, Jenkins, GitLab CI, Kubeflow Pipelines, Airflow, MLflow
