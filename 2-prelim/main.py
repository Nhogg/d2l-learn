import jax
from jax import numpy as jnp

# One-dimensional Tensor
x = jnp.arange(12)
print(x)
print(x.shape)

# Reshape tensor
X = x.reshape(3, 4)
print(X)

# Init a tensor with zeros
print(jnp.zeros((2, 3)))

# Init a tensor with ones
print(jnp.ones((2, 3)))

# Initialize a tensor with a Gaussian distribution
print(jax.random.normal(jax.random.PRNGKey(0), (3, 4)))

# Initialize a tensor with known values
print(jnp.array([[2, 1, 4, 3], [1, 2, 3, 4], [4, 3, 2, 1]]))
