import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(42)
y = np.repeat([0, 1, 2], 50)
class_names = ["Low", "Medium", "High"]

base_means = np.array([
    [45.0, 48.0, 42.0, 44.0],
    [68.0, 70.0, 66.0, 67.0],
    [88.0, 90.0, 87.0, 89.0],
])

x = base_means[y] + rng.normal(loc=0.0, scale=6.5, size=(150, 4))
x = np.clip(x, 0.0, 100.0)

df = pd.DataFrame(x, columns=["Quiz", "Assignment", "Mid_exam", "Final_exam"])
df["Performance_Level"] = [class_names[i] for i in y]
print(df.head())
print("Original shape:", x.shape)

x_scaled = StandardScaler().fit_transform(x)

pca = PCA(n_components=2)
x_pca = pca.fit_transform(x_scaled)
print("PCA shape:", x_pca.shape)
print("PCA explained variance ratio:", np.round(pca.explained_variance_ratio_, 4))

lda = LinearDiscriminantAnalysis(n_components=2)
x_lda = lda.fit_transform(x_scaled, y)
print("LDA shape:", x_lda.shape)

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
for idx, label in enumerate(class_names):
    axes[0].scatter(x_pca[y == idx, 0], x_pca[y == idx, 1], label=label, alpha=0.8)
    axes[1].scatter(x_lda[y == idx, 0], x_lda[y == idx, 1], label=label, alpha=0.8)

axes[0].set_title("PCA (2 Components - Unsupervised)")
axes[0].set_xlabel("PC 1")
axes[0].set_ylabel("PC 2")
axes[0].legend(title="Level")

axes[1].set_title("LDA (2 Components - Supervised)")
axes[1].set_xlabel("LD 1")
axes[1].set_ylabel("LD 2")
axes[1].legend(title="Level")

plt.tight_layout()
plt.savefig("student_pca_vs_lda.png", dpi=150)
plt.show()
