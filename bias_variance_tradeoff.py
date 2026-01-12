import numpy as np
import matplotlib.pyplot as plt

# Training set
X_train = np.array([1, 2, 4, 5])
y_train = np.array([1.5, 5, 7, 11])

# Generate test set randomly (interpolation and extrapolation points)
np.random.seed(42)  # For reproducibility
X_test = np.sort(np.random.uniform(0.5, 6, 20))
# True underlying function (assuming quadratic with noise)
y_test_true = 0.5 + 1.2 * X_test + 0.3 * X_test**2
# Add some noise
y_test = y_test_true + np.random.normal(0, 0.5, len(X_test))

def create_design_matrix(X, p):
    """
    Create design matrix for polynomial regression of degree p
    X: input data (n samples)
    p: polynomial degree
    Returns: design matrix of shape (n, p+1)
    """
    n = len(X)
    design_matrix = np.zeros((n, p + 1))
    for i in range(p + 1):
        design_matrix[:, i] = X**i
    return design_matrix

def fit_polynomial_pseudoinverse(X, y, p):
    """
    Fit polynomial of degree p using pseudoinverse
    """
    # Create design matrix
    A = create_design_matrix(X, p)

    # Compute pseudoinverse
    A_pinv = np.linalg.pinv(A)

    # Find coefficients
    theta = A_pinv @ y

    return theta

def predict(X, theta):
    """
    Make predictions given coefficients
    """
    p = len(theta) - 1
    A = create_design_matrix(X, p)
    return A @ theta

def compute_mse(y_true, y_pred):
    """
    Compute mean squared error
    """
    return np.mean((y_true - y_pred)**2)

# Store results
degrees = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
train_errors = []
test_errors = []
coefficients = []

print("="*80)
print("BIAS-VARIANCE TRADEOFF STUDY: Polynomial Regression")
print("="*80)
print(f"\nTraining set: {list(zip(X_train, y_train))}")
print(f"Number of training samples: {len(X_train)}")
print(f"Number of test samples: {len(X_test)}\n")
print("="*80)

# Fit models for different polynomial degrees
for p in degrees:
    # Fit model
    theta = fit_polynomial_pseudoinverse(X_train, y_train, p)
    coefficients.append(theta)

    # Predictions
    y_train_pred = predict(X_train, theta)
    y_test_pred = predict(X_test, theta)

    # Compute errors
    train_error = compute_mse(y_train, y_train_pred)
    test_error = compute_mse(y_test, y_test_pred)

    train_errors.append(train_error)
    test_errors.append(test_error)

    # Print results
    print(f"\nPolynomial degree p = {p}")
    print(f"  Number of parameters: {p + 1}")
    print(f"  Coefficients θ: {theta}")
    print(f"  ||θ|| (Euclidean norm): {np.linalg.norm(theta):.4f}")
    print(f"  Training MSE: {train_error:.6f}")
    print(f"  Testing MSE: {test_error:.6f}")

    if p <= 3:
        print(f"  Type: Classical linear regression (overdetermined)")
    elif p == 4:
        print(f"  Type: Exact fit (4 points, 5 parameters)")
    else:
        print(f"  Type: Underdetermined (minimum norm solution)")

print("\n" + "="*80)
print("SUMMARY")
print("="*80)
print(f"{'Degree p':<12} {'Parameters':<15} {'Train MSE':<15} {'Test MSE':<15} {'||θ||':<15}")
print("-"*80)
for i, p in enumerate(degrees):
    print(f"{p:<12} {p+1:<15} {train_errors[i]:<15.6f} {test_errors[i]:<15.6f} {np.linalg.norm(coefficients[i]):<15.4f}")

# Visualization
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Plot 1: Training and Test Errors vs Polynomial Degree
ax1 = axes[0, 0]
ax1.plot(degrees, train_errors, 'o-', label='Training Error', linewidth=2, markersize=8)
ax1.plot(degrees, test_errors, 's-', label='Test Error', linewidth=2, markersize=8)
ax1.set_xlabel('Polynomial Degree (p)', fontsize=12)
ax1.set_ylabel('Mean Squared Error', fontsize=12)
ax1.set_title('Bias-Variance Tradeoff', fontsize=14, fontweight='bold')
ax1.legend(fontsize=11)
ax1.grid(True, alpha=0.3)
ax1.set_xticks(degrees)

# Plot 2: Coefficient Norm vs Polynomial Degree
ax2 = axes[0, 1]
norms = [np.linalg.norm(theta) for theta in coefficients]
ax2.plot(degrees, norms, 'o-', color='green', linewidth=2, markersize=8)
ax2.set_xlabel('Polynomial Degree (p)', fontsize=12)
ax2.set_ylabel('||θ|| (Euclidean Norm)', fontsize=12)
ax2.set_title('Coefficient Norm vs Degree', fontsize=14, fontweight='bold')
ax2.grid(True, alpha=0.3)
ax2.set_xticks(degrees)

# Plot 3: Fitted curves for different degrees
ax3 = axes[1, 0]
x_plot = np.linspace(0, 6, 200)
colors = plt.cm.viridis(np.linspace(0, 1, len(degrees)))

for i, p in enumerate([1, 2, 3, 4, 6, 10]):
    idx = degrees.index(p)
    y_plot = predict(x_plot, coefficients[idx])
    ax3.plot(x_plot, y_plot, label=f'p={p}', alpha=0.7, linewidth=2)

ax3.scatter(X_train, y_train, color='red', s=100, zorder=5, label='Training data', edgecolors='black', linewidths=2)
ax3.scatter(X_test, y_test, color='blue', s=50, alpha=0.5, zorder=5, label='Test data', edgecolors='black', linewidths=1)
ax3.set_xlabel('x', fontsize=12)
ax3.set_ylabel('y', fontsize=12)
ax3.set_title('Fitted Polynomials', fontsize=14, fontweight='bold')
ax3.legend(fontsize=9)
ax3.grid(True, alpha=0.3)
ax3.set_xlim([0, 6])

# Plot 4: Train vs Test Error scatter
ax4 = axes[1, 1]
ax4.scatter(train_errors, test_errors, s=100, c=degrees, cmap='viridis', edgecolors='black', linewidths=2)
for i, p in enumerate(degrees):
    ax4.annotate(f'p={p}', (train_errors[i], test_errors[i]),
                xytext=(5, 5), textcoords='offset points', fontsize=9)
ax4.set_xlabel('Training Error', fontsize=12)
ax4.set_ylabel('Test Error', fontsize=12)
ax4.set_title('Test vs Training Error', fontsize=14, fontweight='bold')
ax4.grid(True, alpha=0.3)

# Add diagonal line
max_err = max(max(train_errors), max(test_errors))
ax4.plot([0, max_err], [0, max_err], 'k--', alpha=0.3, label='Test = Train')
ax4.legend(fontsize=9)

plt.tight_layout()
plt.savefig('bias_variance_tradeoff.png', dpi=300, bbox_inches='tight')
print(f"\nPlot saved as 'bias_variance_tradeoff.png'")
plt.show()

print("\n" + "="*80)
print("OBSERVATIONS:")
print("="*80)
print("1. For p=1,2,3: Overdetermined system (more equations than unknowns)")
print("2. For p=4: Exactly determined (can fit all 4 training points perfectly)")
print("3. For p>4: Underdetermined (fewer equations than unknowns)")
print("   - Pseudoinverse gives minimum norm solution")
print("4. Training error decreases as p increases (more flexibility)")
print("5. Test error typically increases for high p (overfitting)")
print("6. Coefficient norm ||θ|| grows significantly for high degrees")
print("="*80)
