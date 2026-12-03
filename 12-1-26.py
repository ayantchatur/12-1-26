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

def maxVal(node):
    current=node
    while current.rightNode != None:
        current=current.rightNode
    return current

def delete(root,key):
    if root==None:
        return root
    elif key<root.data:
        root.leftNode=delete(root.leftNode,key)
    elif key>root.data:
        root.rightNode=delete(root.rightNode,key)
    else:
        if root.leftNode == None and root.rightNode == None:
            return None
        elif root.leftNode == None and root.rightNode != None:
            temp=root.rightNode
            root=None
            return temp
        elif root.leftNode !=None:
            temp=root.leftNode
            maxVal(temp).rightNode=root.rightNode
            root=None
            return temp

def search(root, key):
    if root==None:
        return "Not found"
    elif root.data == key:
        return "Found"
    if key < root.data:
        return search(root.leftNode, key)
    return search(root.rightNode, key)

root=insertion(20)
root=insertion(4,root)
root=insertion(6,root)
root=insertion(3,root)
root=insertion(26,root)
root=insertion(25,root)
root=insertion(100,root)
root=insertion(3,root)
root=delete(root, 20)

print(search(root,26))

inorderTransversal(root)