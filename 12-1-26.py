class Node:
    def __init__(self, data):
        self.data = data
        self.leftNode=None
        self.rightNode=None
        self.count=1

def insertion(node, root=None):
    if root == None:
        return Node(node)
    if node < root.data:
        root.leftNode=insertion(node, root.leftNode)
    elif node > root.data:
        root.rightNode = insertion(node, root.rightNode)
    else:
        root.count+=1
    return root

def inorderTransversal(root):
    if root != None:
        inorderTransversal(root.leftNode)
        print(root.data)
        inorderTransversal(root.rightNode)

def delete(root,key):
    if root==None:
        return root
    elif key<root.data:
        root.leftNode=delete(root.leftNode,key)
    elif key>root.data:
        root.rightNode=delete(root.rightNode,key)
    elif key==root.data:
        if root.leftNode == None and root.rightNode == None:
            return None
        elif root.leftNode == None and root.rightNode != None:
            return root.rightNode
        elif root.leftNode !=None:
            root.leftNode.rightNode=root.rightNode
            return root.leftNode
        

root=insertion(20)
root=insertion(4,root)
root=insertion(6,root)
root=insertion(3,root)
root=insertion(26,root)
root=insertion(25,root)
root=insertion(100,root)
root=insertion(3,root)
delete(root, 4)

inorderTransversal(root)