import numpy as np
from sklearn.model_selection import train_test_split
from sklearn import tree
from sklearn.metrics import roc_auc_score

from stable_trees.tree_distance import tree_distance

# Function to generate bootstrapped datasets
def bootstrap_data_indices(data_array, num_datasets):
    indices = []
    for _ in range(num_datasets):
        indices.append(np.random.choice(len(data_array), len(data_array), replace=True))
    return indices

# Function to compute single tree mean distance from a list of trees
def tree_mean_distance(tree_model, tree_list, features_names, features_lower_bounds, features_upper_bounds, depth):
    sum_dist = 0
    for tree in tree_list:
        sum_dist = sum_dist + tree_distance(tree, tree_model, features_names, features_lower_bounds, features_upper_bounds, depth)

    return sum_dist/len(tree_list)


def stable_tree_selection(train_x, train_y, test_x_list, test_y_list, DT_random_state, tree_depth_list, max_leaf_nodes_list, features_names, features_lower_bounds, features_upper_bounds):
    # tree_depth_list = list of tree depth for the training
    # max_leaf_nodes_list = list of minimum samples leaf for the training
    
    np.random.set_state(DT_random_state)

    # compute number of trees to fit (depends from hyperparameters)
    n_trees = len(tree_depth_list)*len(max_leaf_nodes_list)

    # get max depth for path distance formula
    depth = max(tree_depth_list)

    # split train_x in two parts for the bootstrap process
    train_x0, train_x1, train_y0, train_y1 = train_test_split(train_x, train_y, test_size=0.3, stratify=train_y)

    # generate datasets 0 from bootstrapping
    indices_list = bootstrap_data_indices(train_x0, n_trees)
    train_xo_list = []
    train_y0_list = []
    for indices in indices_list:
        train_xo_list.append(train_x0[indices])
        train_y0_list.append(train_y0[indices])
    

    # train trees for the generated datasets 0
    tree_0_dic = {}
    train_0_id = 0
    for depth in tree_depth_list:
        for max_leaf in max_leaf_nodes_list:
            DT_model = tree.DecisionTreeClassifier(criterion='gini', class_weight = None, max_depth = depth, max_leaf_nodes = max_leaf)
            # Fit the model
            tree_0_dic[str(depth), str(max_leaf)] = DT_model.fit(train_xo_list[train_0_id], train_y0_list[train_0_id])
            train_0_id = train_0_id + 1


    # generate datasets from bootstrapping of whole data
    indices_list = bootstrap_data_indices(train_x, n_trees)
    train_x_list = []
    train_y_list = []
    for indices in indices_list:
        train_x_list.append(train_x[indices])
        train_y_list.append(train_y[indices])

    
    # train trees for the whole generated datasets
    tree_dic = {}
    train_id = 0
    for depth in tree_depth_list:
        for max_leaf in max_leaf_nodes_list:
            DT_model = tree.DecisionTreeClassifier(criterion='gini', class_weight = None, max_depth = depth, max_leaf_nodes = max_leaf)
            # Fit the model
            tree_dic[str(depth), str(max_leaf)] = DT_model.fit(train_x_list[train_id], train_y_list[train_id])
            train_id = train_id + 1


    output_dict = {}
    for depth in tree_depth_list:
        for max_leaf in max_leaf_nodes_list:
             mean_distance = tree_mean_distance(tree_dic[str(depth), str(max_leaf)], list(tree_0_dic.values()), features_names, features_lower_bounds, features_upper_bounds, depth)
             roc_auc_list = []
             for test_x, test_y in zip(test_x_list, test_y_list):
                roc_auc = roc_auc_score(test_y, tree_dic[str(depth), str(max_leaf)].predict(test_x))
                roc_auc_list.append(roc_auc)
             roc_auc_list = np.array(roc_auc_list)
             output_dict[str(depth), str(max_leaf)] = (tree_dic[str(depth), str(max_leaf)], mean_distance, np.mean(roc_auc_list))
    
    return (output_dict, list(tree_0_dic.values()))