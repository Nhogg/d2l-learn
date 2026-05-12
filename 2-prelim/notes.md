# 2.1 Data Manipulation
In order to do anything, we need a way to store and manipulate data.
There are two general operations:
- Acquire data
- Process data
There is no point in acquiring data without a way to store it, so we can begin with n-dimensional
arrays, known as *tensors*.

## 2.1.1 Getting started
A tensor represents a (possibly multidimensional) array of numerical values. When it is
one-dimensional, we call it a vector. With two aces, a tensor is called a matrix. With $k > 2$, we
call the object a $k^{th}$ order tensor.
We can access a tensor's shape (the length along each axis) by inspecting its shape attribute.

We can change the shape of a tensor without altering its size or values by invoking `reshape`.
For example, we can transform our vector x whose shape is (12) to a matrix X with shape (3, 4). This
new tensor retains all elements but reconfigures them into a matrix.

We don't need to specify every shape component. Since we know the tensor's size, we can determine
the correct width or height from the size and one dimension.

We can also initialize arrays with zeros or ones, seen in the code.

Additionally, we can initialize a tensor with a sampling from a probability distribution, for
example to initialize the parameters of a neural network.

## 2.1.2
We can index tensor lists. To access an element based on its position relative to the end of the
list, we can use negative indexing. Finally, we can access whole ranges of indices via slicing 
