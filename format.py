import json
import re

text = """CS229 Course Notes Summary

Chapter 1: Linear regression
Discusses predicting continuous values (e.g., housing prices) using linear functions. Introduces the LMS (least mean squares) update rule, gradient descent, and distinguishes between batch and stochastic gradient descent.

Chapter 2: Classification and logistic regression
Introduces binary classification and the logistic (sigmoid) function. Explains likelihood maximization to fit parameters and touches on the perceptron algorithm and multi-class classification.

Chapter 3: Generalized linear models
Discusses the exponential family of distributions (including Bernoulli and Gaussian) and how to construct GLMs by assuming the distribution belongs to this family and relating the natural parameter linearly to the inputs.

Chapter 4: Generative learning algorithms
Contrasts discriminative learning with generative learning. Introduces Gaussian discriminant analysis (GDA) by modeling class conditionals as multivariate normal distributions and applying Bayes' rule for predictions.

Chapter 5: Kernel methods
Explains using feature maps to handle non-linear models by mapping attributes to high-dimensional feature spaces. Introduces the kernel trick to compute inner products efficiently without explicitly calculating the high-dimensional vectors.

Chapter 6: Support vector machines
Discusses functional and geometric margins. Introduces SVMs as optimal margin classifiers to separate data with a large gap and outlines the objective of maximizing the geometric margin.

Chapter 7: Deep learning
Overviews learning non-linear models and neural networks. Introduces single-neuron models using the ReLU activation function, and explains loss functions for regression and classification along with optimizers like SGD.

Chapter 8: Generalization
Analyzes model generalization to unseen test examples and explores the bias-variance tradeoff. Illustrates how complex models have low bias but high variance, often leading to overfitting, while simple models underfit.

Chapter 9: Regularization and model selection
Explains adding a regularization term (like L1 or L2/weight decay) to the loss function to control model complexity and prevent overfitting. Discusses implicit regularization in deep learning and model selection via cross-validation.

Chapter 10: Clustering and the k-means algorithm
Describes unsupervised learning for clustering unlabeled data. Details the k-means algorithm, which uses cluster centroids and coordinate descent on a distortion function, noting its susceptibility to local optima.

Chapter 11: EM algorithms
Describes the Expectation-Maximization algorithm for density estimation, specifically for a mixture of Gaussians. Explains the E-step (guessing latent variables) and M-step (updating parameters) and touches upon Jensen's inequality.

Chapter 12: Principal components analysis
Explains PCA for dimensionality reduction. Details data normalization and finding the major axes of variation by calculating the principal eigenvectors of the empirical covariance matrix.

Chapter 13: Independent components analysis
Discusses recovering independent sources from mixed observations, using the cocktail party problem as an example. Explains the unmixing matrix, inherent ambiguities, and the requirement for non-Gaussian data.

Chapter 14: Self-supervised learning and foundation models
Introduces pretraining large models on massive unlabeled data and adapting them to downstream tasks. Mentions self-supervised methods like contrastive learning for vision and Transformers for language models.

Chapter 15: Reinforcement learning
Defines Markov decision processes (MDPs), value functions, and Bellman equations. Covers value iteration and policy iteration algorithms for finding optimal policies.

Chapter 16: LQR, DDP and LQG
Covers finite-horizon MDPs where optimal policies can be non-stationary. Focuses on Linear Quadratic Regulation (LQR) as a continuous-state model solved efficiently via dynamic programming.

Chapter 17: Policy Gradient (REINFORCE)
Explains policy gradient methods for optimizing reinforcement learning policies directly. Covers deriving the gradient of the log probability of trajectories and introducing baselines to reduce estimator variance.
"""

formats = []
title_match = re.search(r"CS229 Course Notes Summary", text)
if title_match:
    formats.append({
        "startIndex": title_match.start() + 1,
        "endIndex": title_match.end() + 1,
        "style": "heading1"
    })

for match in re.finditer(r"Chapter \d+: [^\n]+", text):
    formats.append({
        "startIndex": match.start() + 1,
        "endIndex": match.end() + 1,
        "style": "heading2"
    })

print(json.dumps(formats))
