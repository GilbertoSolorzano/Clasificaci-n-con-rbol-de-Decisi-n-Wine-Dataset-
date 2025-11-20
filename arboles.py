from matplotlib import pyplot as plt
from sklearn.datasets import load_wine
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from random import *

wine = load_wine()
x, y = wine.data, wine.target

y_train, y_test, x_train, x_test = train_test_split(y,x,test_size=0.20,random_state=18)
decision_tree1 = DecisionTreeClassifier(max_depth=None)
decision_tree = decision_tree1.fit(x_train, y_train)
rules = export_text(decision_tree, feature_names=wine.feature_names)
print(rules)
from sklearn import tree
tree.plot_tree(decision_tree, feature_names=wine.feature_names, class_names=wine.target_names, filled=True)
plt.show()

print("Precision en datos de prueba:", decision_tree.score(x_test, y_test))

