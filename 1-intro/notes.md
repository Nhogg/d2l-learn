# 1.1 Motivation
Motivating thinking: although we do not know how to directly tell a computer how to map from inputs
to outputs. we are, as humans, able to recognize inputs and generate outputs.

Thus, we can collect datasets and design a flexible system with paramaterized behavior. We can then
use the dataset to determien the best possible parameter values.

Once parameters have been tuned to produce a good result, they are fixed and the program becomes a
model. The set of all distinct programs that we can produce by simply manipulating parameters is
caled a family of models, and the program that uses our dataset to choose the parameters is called a
learning algorithm.

Before engaging the learning model, we must define the problem, determine the desired inputs and
outputs, and choose an approproiate model family. 

# 1.2 Key Components
There are several core components of every machine learning model:
1. The data that we can learn from
2. A model of how to transform the data
3. An objective function that quantifies how well the model is doing
4. An algorithm to adjust the model's parameters to optimize the objective function

## 1.2.1 Data
In order to work with data in this context, we need to come up with a numerical representation. Each
example (dta point, instance, sample) typically consists of a set of attributes called features
(also called covariates or inputs) that the model uses to make its predictions. In supervised
learning, our goal is to predict the value of an attribute called the label or target, that is not
part of the model's input.

If we were working with image data, for example, each example might consist of an individual photo
(the features) and a number indicating the category containing the image (the label). The photograph
would be represented numerically as three grids of numerical values representing the brightness of
red, green. and blue light at each location.

When every example is characterized by the same number of numerical features, we say that the inputs
are fixed-length vectors and call the length of those vectors the dimensionality of the data. Not
all data is fixed length, though. One advantage of deep learning is that we can handle varying
length data.

In general, the more data we have, the easier it is to train a model. 

Having large amounts of bad data is not inherently better having small amounts of good data. We need
the right data, "garbage in, garbage out." In different contexts, garbage data has different
impacts. But, in general, good data is good.

## 1.2.2 Models
Most machine learning involves transforming data. Different models are used for different tasks.
Deep learning is different from classical approaches due to the differing models used.

## 1.2.3 Objective Functions
Machine learning was introduced as learning from experience. In this context, learnign means
imporving at some task over time. We can ask: what constitutes improvement?

In order to develop a formal mathematical system of learning machines, we must have formal measures
of how good or bad our models are. In optimization, these are called objective functions. They are
typically defined so that lower is better. Thus, they are called loss functions.

When trying to predict numerical values, the most common loss function is squared error, or the
squared difference between the prediction and the ground truth target. For classification, the most
common objective is to minimize error rate. Some objectives (squared error) are easy to optimize,
while others (error rate) are difficult due to non-differentiability or other complications. In that
case, it is common to optimize a surrogate objective.

During optimization, we think of the loss as a function of the model's parameters and treat the
training dataset as a constant. We learn the best values of the parameters by minimizing the loss
incurred on a set consisting of some number of examples collected for training. However, doing well
on trainign data does not guarantee that we will do well on unseen dataa. We then split the data
into two partitions: train and test. Train is used to learn model parameters, and test is held out
to test that learning. When a model performs well on training set but fails to generalize to unseen
data, we say that it is overfitting to the training data.

## 1.2.4 Optimization Algorithms
Once we have data and representation, model, and objective function, we require an algorithm capable
of searching for the best possible parameters for minimizing the loss function. Popular algorithms
for this are based on an approach called gradient descent. At each tep, this method checks to see,
for each parameter, how that training set loss would change if you altered the paramater by a
small amount. It would then update the parameter in the drection that lowers the loss. 

# 1.3 Kinds of Machine Learning Problems
Broad overview of machine laerning problems

## 1.3.1 Supervised Learning
Supervised learning describes tasks where we are given a dataset containing both features and labels
and asked to produce a model that










