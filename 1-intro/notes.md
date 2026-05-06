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
